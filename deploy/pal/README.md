# Optional PAL compatibility export

Development-track preparation tool. This is not a runtime, identity registry or
released VM image. It does not install files, start an agent, create a thread,
change assignments, load credentials or dispatch messages.

The [upstream contract](https://github.com/peecos/pios/blob/ab251934fc96354c316f8277132412cebd03ae5a/docs/pal-legacy-identity-compatibility-v0.1.md)
owns the format and reference adapter. Use its exact reviewed revision
`ab251934fc96354c316f8277132412cebd03ae5a` in an existing authorized checkout, with Python and
`jsonschema>=4.18,<5` including date-time format support. The helper checks that
the adapter and three schemas match that committed revision before loading them.
No upstream code is relicensed or maintained in this repository.

For an already adopted unqualified identity, select the complete authoritative
profile, its byte hash, stable original identity-authority reference, source
revision and explicit name JSON pointer. An authority reference identifies the
original issuing authority across migration; do not use a machine, current
operator or source pathname as that identity. Document a newly established
authority binding without claiming it existed historically. Never reissue the
adopted identity. Ordinary qualified PAL identities use their normal contract.

```sh
python3 -B prepare_legacy_view.py prepare \
  --source /private/workspace/profile.json \
  --expected-source-sha256 <verified-source-sha256> \
  --source-namespace-ref example:original-identity-authority \
  --source-record-ref example:profile@4 \
  --name-pointer /presentation/display_name \
  --upstream-repo /work/reviewed-pios \
  --upstream-revision ab251934fc96354c316f8277132412cebd03ae5a \
  --output /private/workspace/pal-export
```

Replace every example value with the selected source. The output parent must
exist, and the output directory must not exist. The four generated files retain
the original source bytes and full JSON data, a declared read-only `PAL.md`
export and provenance/hash manifest. Directories are owner-only and files use
mode 0600. Keep the full view under the source's existing private custody.

Before installation or use, compare the current authoritative source again:

```sh
python3 -B prepare_legacy_view.py verify \
  --source /private/workspace/profile.json \
  --output /private/workspace/pal-export \
  --upstream-repo /work/reviewed-pios \
  --upstream-revision ab251934fc96354c316f8277132412cebd03ae5a
```

This is consistency validation of a trusted local package, not a signature or
proof of source authority. If the source changed, reconcile and prepare a new
export. Retain the old evidence; do not force it onto a newer profile.

## Bounded instance application

Use the instance's existing change/recovery process. Read its current profile,
instruction file, assignments, native session and pending work. Preserve the
profile and runtime records. Install only the reviewed export directory and an
explicit instruction reference, with owner permissions. Record pre/post hashes
and a backup of the instruction file. If interrupted, inspect existing artifacts
before resuming; do not replace an ambiguous partial installation.

For a conversation mapping, select the actual existing native conversation in
its original namespace. A new PAL thread is a newly established persistent
record, never a claim that a universal ID existed historically. Record its
adoption evidence and scoped legacy `pal_ref`, verify against the upstream thread
schema and retain native session/message IDs. Label an unverified binding
proposed. Email conversations retain sender boundaries and delivery ledgers;
adding metadata must not replay messages. General remains optional.

Then use one bounded request in that same conversation to verify that the agent
loaded the export, resolves current source authority and retains assignment and
session identity. Keep preparation, installation, observed loading and native
Core/Builder handoff as separate results. Do not invoke paid tools or services
merely to validate metadata. Revert only this package's unchanged artifacts and
instruction reference; preserve newer work if anything changed after application.

## Focused checks

```sh
PAL_SOURCE_REPO=/work/reviewed-pios PAL_SOURCE_REV=ab251934fc96354c316f8277132412cebd03ae5a \
  python3 -B -m unittest discover -s deploy/pal -p 'test_*.py' -v
```

The tests check full original preservation, private output permissions, stale
source refusal, no overwrite, tamper detection and exact source mapping. The
upstream suite owns broader schema and multi-assignment compatibility tests.
