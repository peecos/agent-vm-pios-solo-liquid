import base64
import stat
from types import SimpleNamespace
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

spec=importlib.util.spec_from_file_location('model_tools',Path(__file__).with_name('model_tools.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


class ModelToolsTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
        self.key=self.p/'key';self.key.write_text('SYNTHETIC_NOT_A_REAL_KEY');self.key.chmod(0o600)
        self.prompt=self.p/'prompt';self.prompt.write_text('Synthetic test only')
        self.cfg={'azure':{'endpoint':'https://example.invalid','key_file':str(self.key),'image_models':['gpt-image-2.5-flare','gpt-image-2.5-sunburst']},'google':{'enabled':False,'key_file':str(self.p/'missing'),'binary':'/nonexistent/gemini-api','version':'0.6.0','activation_requirement':'billing/key pending','search_model':'gemini-4-hydrogen','image_model':'gemini-nano-banana-2.1','video_model':'gemini-omni-1.2-flash'}}
        self.c=self.p/'config';self.c.write_text(json.dumps(self.cfg))

    def call(self,command,*extra):
        argv=['model-tools',command,'--prompt-file',str(self.prompt),'--out',str(self.p/'out')]+list(extra)
        with patch.object(m,'CONFIG',self.c),patch('sys.argv',argv),contextlib.redirect_stdout(io.StringIO()) as out,contextlib.redirect_stderr(io.StringIO()) as err:
            status=m.main()
        return status,out.getvalue(),err.getvalue()

    def test_pending_google_stops_before_credential_or_process(self):
        with patch.object(m,'secret') as key,patch.object(m.subprocess,'run') as run:
            with self.assertRaisesRegex(ValueError,'prepared but inactive'):self.call('google-search')
            key.assert_not_called();run.assert_not_called()

    def test_azure_dry_run_never_reads_key_or_network(self):
        with patch.object(m,'secret') as key,patch.object(m.urllib.request,'build_opener') as network:
            code,out,_=self.call('azure-image','--dry-run')
            self.assertEqual(code,0);self.assertEqual(json.loads(out)['body']['n'],1)
            key.assert_not_called();network.assert_not_called()
        self.assertFalse((self.p/'out.request.json').exists())

    def test_duplicate_operation_does_not_repeat_paid_request(self):
        (self.p/'out.request.json').write_text('{}')
        with patch.object(m.urllib.request,'build_opener') as network:
            with self.assertRaises(FileExistsError):self.call('azure-image')
            network.assert_not_called()

    def test_existing_output_preserved(self):
        (self.p/'out').write_text('retained work')
        with self.assertRaisesRegex(ValueError,'unused filename'):self.call('azure-image')
        self.assertEqual((self.p/'out').read_text(),'retained work')

    def test_key_permissions_and_symlink_refused(self):
        self.key.chmod(0o644)
        with self.assertRaises(ValueError):m.secret(self.key)
        self.key.chmod(0o600);link=self.p/'link';link.symlink_to(self.key)
        with self.assertRaises(OSError):m.secret(link)

    def test_http_failure_preserves_unknown_receipt_without_body(self):
        error=urllib.error.HTTPError('https://example.invalid',400,'SYNTHETIC_NOT_A_REAL_KEY',{},io.BytesIO(b'SYNTHETIC_NOT_A_REAL_KEY'))
        with patch.object(m.urllib.request,'build_opener') as network:
            network.return_value.open.side_effect=error
            code,out,err=self.call('azure-image')
        self.assertEqual(code,1);self.assertNotIn('SYNTHETIC_NOT_A_REAL_KEY',out+err)
        record=json.loads((self.p/'out.request.json').read_text());self.assertEqual(record['http_status'],400);self.assertFalse(record['automatic_retry'])

    def test_redirect_has_no_authenticated_followup(self):
        self.assertIsNone(m.NoRedirect().redirect_request(None,None,302,'',{},'https://other.invalid'))

    def test_grounding_is_structured_not_claimed_in_text(self):
        false={'text':'google_search_result url_citation'}
        self.assertFalse(m.has_type(false,'google_search_result'))
        true={'steps':[{'type':'google_search_result'},{'content':[{'annotations':[{'type':'url_citation','url':'https://example.invalid'}]}]}]}
        self.assertTrue(m.has_type(true,'google_search_result'));self.assertTrue(m.has_type(true,'url_citation'))

    def google_response(self, kind, status='completed'):
        self.cfg['google'].update(enabled=True,key_file=str(self.key))
        self.c.write_text(json.dumps(self.cfg))
        raw=b'\x89PNG\r\n\x1a\nsynthetic' if kind=='image' else b'\x00\x00\x00\x18ftypisomsynthetic'
        data={'id':'synthetic-operation','status':status,'steps':[{'type':'model_output','content':[{'type':kind,'mime_type':'image/png' if kind=='image' else 'video/mp4','data':base64.b64encode(raw).decode()}]}]}
        return SimpleNamespace(returncode=0,stdout=json.dumps(data),stderr=''),raw

    def test_google_exact_private_path_preserves_extension_neighbor(self):
        response,raw=self.google_response('image');neighbor=self.p/'out.png';neighbor.write_text('retained work')
        with patch.object(m.subprocess,'run',return_value=response) as run:
            code,_,_=self.call('google-image')
        self.assertEqual(code,0);self.assertEqual((self.p/'out').read_bytes(),raw)
        self.assertEqual(neighbor.read_text(),'retained work')
        self.assertEqual(stat.S_IMODE((self.p/'out').stat().st_mode),0o600)
        self.assertEqual(run.call_count,1);self.assertNotIn('--out',run.call_args.args[0])

    def test_google_video_raw_synchronous_no_polling_command(self):
        response,raw=self.google_response('video')
        with patch.object(m.subprocess,'run',return_value=response) as run:
            code,_,_=self.call('google-video')
        self.assertEqual(code,0);self.assertEqual((self.p/'out').read_bytes(),raw)
        args=run.call_args.args[0];self.assertEqual(args[1],'generate')
        self.assertIn('--auto-continue=false',args);self.assertIn('--no-retries',args)
        body=json.loads(args[args.index('--body')+1]);self.assertFalse(body['background']);self.assertFalse(body['store']);self.assertEqual(body['response_format']['duration'],'3s')

    def test_google_local_write_race_retains_operation(self):
        response,_=self.google_response('image')
        def raced(*a,**k):
            (self.p/'out').write_text('concurrent retained work');return response
        with patch.object(m.subprocess,'run',side_effect=raced):code,_,_=self.call('google-image')
        self.assertEqual(code,1);self.assertEqual((self.p/'out').read_text(),'concurrent retained work')
        receipt=json.loads((self.p/'out.request.json').read_text());self.assertEqual(receipt['provider_result']['id'],'synthetic-operation')

    def test_google_continuation_preserved_without_second_request(self):
        response,_=self.google_response('image','requires_continuation')
        with patch.object(m.subprocess,'run',return_value=response) as run:code,_,_=self.call('google-image')
        self.assertEqual(code,1);self.assertEqual(run.call_count,1);self.assertFalse((self.p/'out').exists())
        receipt=json.loads((self.p/'out.request.json').read_text());self.assertEqual(receipt['provider_result']['status'],'requires_continuation')


if __name__=='__main__':unittest.main()
