#!/usr/bin/env python3
"""Prepare private PAL compatibility files; never change a source or a runtime."""
import argparse
import hashlib
import types
import json
import os
from pathlib import Path
import re
import subprocess

UPSTREAM_FILES = (
    'scripts/pal_legacy_view.py',
    'docs/schemas/pal-profile-v0.1.schema.json',
    'docs/schemas/pal-thread-v0.1.schema.json',
    'docs/schemas/pal-legacy-identity-view-v0.1.schema.json',
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def adapter(repo, revision):
    """Load only the exact reviewed upstream helper and local schemas."""
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('Use a complete committed upstream revision')
    hashes = {}
    verified = {}
    for name in UPSTREAM_FILES:
        expected = subprocess.check_output(
            ['git', 'show', f'{revision}:{name}'], cwd=repo)
        if (repo / name).read_bytes() != expected:
            raise ValueError('Upstream working files differ from the selected revision')
        hashes[name] = sha(expected)
        verified[name] = expected
    module = types.ModuleType('pal_legacy_view')
    module.__file__ = str(repo / UPSTREAM_FILES[0])
    exec(compile(verified[UPSTREAM_FILES[0]], module.__file__, 'exec',
                 dont_inherit=True), module.__dict__)
    return module, hashes


def prepare(source_path, output, *, expected_sha256, source_namespace_ref,
            source_record_ref, name_pointer, upstream_repo, upstream_revision,
            source_schema_ref=None):
    source_bytes = source_path.read_bytes()
    if sha(source_bytes) != expected_sha256:
        raise ValueError('Source changed since selection; reconcile before preparing')
    source = json.loads(source_bytes)
    module, upstream_hashes = adapter(upstream_repo, upstream_revision)
    view = module.build_view(
        source, source_namespace_ref=source_namespace_ref,
        source_record_ref=source_record_ref, id_pointer='/agent_id',
        name_pointer=name_pointer, source_schema_ref=source_schema_ref)
    if module.restore_source(view) != source:
        raise ValueError('Source data did not round trip')
    identity = json.dumps(view['pal'], indent=2, ensure_ascii=True)
    record_ref = json.dumps(source_record_ref, ensure_ascii=True)
    definition = f'''# Pal compatibility export

Generated read-only view using `pal.legacy-identity-view` v0.1.
The retained legacy identity below is not an ordinary standalone PAL profile.

```json
{identity}
```

The authoritative definition remains the existing source record: {record_ref}.
Read that current source and its governing instructions before continuing work.
The complete captured record is in `pal-identity-view.json`; original bytes are
retained in `profile.source.json`. `compatibility-manifest.json` records the
selected source byte hash and upstream revision. If the source changes, use its
current authority and regenerate this export; never edit this as a second master.

Explicitly load this file through the existing agent instruction mechanism.
This file is not automatically discovered. It adds no tools, permissions,
assignments, native session restoration or message dispatch. Existing assignment,
execution, email and pending-operation records retain their authority and IDs.
Native conversation IDs remain in their original namespaces. This package does
not create a PAL thread or claim a live conversation binding was verified.
'''
    files = {
        'profile.source.json': source_bytes,
        'pal-identity-view.json': (json.dumps(view, indent=2, ensure_ascii=False) + '\n').encode(),
        'PAL.md': definition.encode(),
    }
    manifest = {
        'record_type': 'staff.pal-compatibility-export', 'schema_version': '0.1',
        'source_path': str(source_path), 'source_sha256': expected_sha256,
        'source_record_ref': source_record_ref,
        'source_namespace_ref': source_namespace_ref,
        'upstream_repository': 'https://github.com/peecos/pios',
        'upstream_revision': upstream_revision, 'upstream_sha256': upstream_hashes,
        'files': {name: sha(data) for name, data in files.items()},
        'status': 'prepared; installation and live loading are separate',
    }
    files['compatibility-manifest.json'] = (json.dumps(manifest, indent=2) + '\n').encode()
    # All validation precedes writes. Never overwrite an existing export.
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    for name, data in files.items():
        fd = os.open(output / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
    return manifest


def verify(source_path, output, upstream_repo, upstream_revision):
    manifest = json.loads((output / 'compatibility-manifest.json').read_bytes())
    if manifest['upstream_revision'] != upstream_revision:
        raise ValueError('Upstream revision differs from export')
    source_bytes = source_path.read_bytes()
    if sha(source_bytes) != manifest['source_sha256']:
        raise ValueError('Source changed; export is stale')
    for name in ('profile.source.json', 'pal-identity-view.json', 'PAL.md'):
        if sha((output / name).read_bytes()) != manifest['files'][name]:
            raise ValueError('Export file changed')
    if (output / 'profile.source.json').read_bytes() != source_bytes:
        raise ValueError('Retained source bytes differ')
    module, hashes = adapter(upstream_repo, upstream_revision)
    if hashes != manifest['upstream_sha256']:
        raise ValueError('Upstream files differ')
    view = json.loads((output / 'pal-identity-view.json').read_bytes())
    if module.restore_source(view) != json.loads(source_bytes):
        raise ValueError('Retained source data differs')
    if (view['source_namespace_ref'] != manifest['source_namespace_ref'] or
            view['source_record_ref'] != manifest['source_record_ref']):
        raise ValueError('Source references differ')
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('prepare', 'verify'))
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--upstream-repo', type=Path, required=True)
    parser.add_argument('--upstream-revision', required=True)
    parser.add_argument('--expected-source-sha256')
    parser.add_argument('--source-namespace-ref')
    parser.add_argument('--source-record-ref')
    parser.add_argument('--name-pointer')
    parser.add_argument('--source-schema-ref')
    args = parser.parse_args()
    if args.operation == 'prepare':
        for key in ('expected_source_sha256', 'source_namespace_ref',
                    'source_record_ref', 'name_pointer'):
            if not getattr(args, key):
                parser.error('--' + key.replace('_', '-') + ' is required for prepare')
        prepare(args.source, args.output, expected_sha256=args.expected_source_sha256,
                source_namespace_ref=args.source_namespace_ref,
                source_record_ref=args.source_record_ref, name_pointer=args.name_pointer,
                upstream_repo=args.upstream_repo, upstream_revision=args.upstream_revision,
                source_schema_ref=args.source_schema_ref)
    else:
        verify(args.source, args.output, args.upstream_repo, args.upstream_revision)
    print(json.dumps({'status': 'passed', 'operation': args.operation}))


if __name__ == '__main__':
    main()
