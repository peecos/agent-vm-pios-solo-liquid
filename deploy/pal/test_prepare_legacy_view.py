import copy
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest

from prepare_legacy_view import adapter, prepare, verify


class CompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.repo = Path(os.environ['PAL_SOURCE_REPO'])
        self.revision = os.environ['PAL_SOURCE_REV']
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'profile.json'
        self.output = self.root / 'pal'
        self.data = {
            'agent_id': 'agent_40000000-0000-4000-8000-000000000001',
            'presentation': {'display_name': 'Personal Assistant'},
            'accountability': {'assignment_id': 'assignment-retained'},
            'execution_bindings': [{'session_id': 'native-session-retained'}],
            'extensions': {'unknown:pending': {'operation': 'retained', 'value': [0, None, False]}},
        }
        self.source.write_text(json.dumps(self.data, indent=4))
        self.args = dict(
            expected_sha256=hashlib.sha256(self.source.read_bytes()).hexdigest(),
            source_namespace_ref='example:original-identity-authority',
            source_record_ref='example:profile@4',
            name_pointer='/presentation/display_name',
            upstream_repo=self.repo, upstream_revision=self.revision)

    def prepare(self):
        return prepare(self.source, self.output, **self.args)

    def test_preserves_original_bytes_and_full_source_without_activation(self):
        original = self.source.read_bytes()
        self.prepare()
        verify(self.source, self.output, self.repo, self.revision)
        self.assertEqual(original, self.source.read_bytes())
        self.assertEqual(original, (self.output / 'profile.source.json').read_bytes())
        view = json.loads((self.output / 'pal-identity-view.json').read_bytes())
        self.assertEqual(view['source_record'], self.data)
        self.assertEqual(view['pal']['pal_id'], self.data['agent_id'])
        self.assertNotIn('thread_id', view)
        self.assertEqual(self.output.stat().st_mode & 0o777, 0o700)
        for path in self.output.iterdir():
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)

    def test_stale_input_and_existing_output_are_refused(self):
        self.source.write_text(json.dumps({**self.data, 'revision': 'new'}))
        with self.assertRaises(ValueError): self.prepare()
        self.assertFalse(self.output.exists())
        self.source.write_text(json.dumps(self.data, indent=4))
        self.prepare()
        before = {p.name: p.read_bytes() for p in self.output.iterdir()}
        with self.assertRaises(FileExistsError): self.prepare()
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.output.iterdir()})
        self.source.write_text(json.dumps({**self.data, 'revision': 'new'}))
        with self.assertRaises(ValueError):
            verify(self.source, self.output, self.repo, self.revision)

    def test_mismatch_and_changed_artifact_are_refused(self):
        self.prepare()
        module, _ = adapter(self.repo, self.revision)
        view = json.loads((self.output / 'pal-identity-view.json').read_bytes())
        altered = copy.deepcopy(view)
        altered['pal']['pal_name'] = 'Replacement'
        with self.assertRaises(ValueError): module.validate_view(altered)
        (self.output / 'PAL.md').write_text('changed')
        with self.assertRaises(ValueError):
            verify(self.source, self.output, self.repo, self.revision)


if __name__ == '__main__':
    unittest.main()
