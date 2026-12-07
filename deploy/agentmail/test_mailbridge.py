"""Meaningful boundary and uncertain-delivery tests, without network or real mail."""
import copy
import concurrent.futures
import importlib.util
from pathlib import Path
import tempfile
import unittest
import uuid

spec = importlib.util.spec_from_file_location('mailbridge', Path(__file__).with_name('mailbridge.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)


class FakeProvider:
    def __init__(self):
        self.messages = {}; self.posts = []; self.fail_after_send = False; self.readback_fails = False
        self.pages = {}; self.list_calls = []

    def get(self, mid):
        if self.readback_fails: raise m.Refusal('provider_transport_or_response_unknown')
        return copy.deepcopy(self.messages[mid])

    def call(self, method, suffix='', data=None, params=None, idem=None):
        if method == 'GET':
            self.list_calls.append(params)
            if self.pages: return copy.deepcopy(self.pages[params.get('page_token')])
            return {'messages': list(self.messages.values()), 'next_page_token': None}
        self.posts.append((suffix, copy.deepcopy(data), idem))
        mid = '<sent-' + str(len(self.posts)) + '@example.test>'
        parent = None if suffix == '/messages/send' else list(self.messages.values())[0]
        thread = parent['thread_id'] if parent else str(uuid.uuid4())
        self.messages[mid] = {**copy.deepcopy(data), 'message_id': mid, 'thread_id': thread,
                              'from': 'agents@example.test', 'labels': ['sent'],
                              'in_reply_to': parent['message_id'] if parent else None,
                              'subject': ('Re: ' + parent['subject']) if parent else data['subject']}
        if self.fail_after_send: raise m.Refusal('provider_transport_or_response_unknown')
        return {'message_id': mid, 'thread_id': thread}


class MailTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.provider = FakeProvider()
        self.policy = {'inbox': 'agents@example.test', 'allowed_uids': [123],
                       'allowed_recipients': ['owner@example.test'], 'sending_enabled': True}
        self.bridge = m.Bridge(self.tmp.name, self.policy, self.provider)

    def tearDown(self): self.bridge.close(); self.tmp.cleanup()

    def draft(self, **extra):
        request = {'action': 'draft', 'operation_id': str(uuid.uuid4()), 'agent_name': 'Builder',
                   'execution_ref': 'synthetic-cli-session', 'work_ref': 'synthetic-task',
                   'to': 'owner@example.test', 'subject': 'Setup', 'text': 'Synthetic message.'}
        request.update(extra); return self.bridge.dispatch(123, request)

    def send(self, draft):
        return self.bridge.dispatch(123, {'action': 'send', 'operation_id': draft['id'],
                                    'payload_sha256': draft['payload_sha256'], 'owner_request_ref': 'synthetic-test-only'})

    def test_position_not_invented_and_topics_separate(self):
        one, two = self.draft(), self.draft(agent_name='Research')
        self.assertNotEqual(one['conversation_id'], two['conversation_id'])
        self.assertNotEqual(one['payload']['subject'], two['payload']['subject'])
        self.assertIsNone(one['actor']['position_ref']); self.assertEqual(self.provider.posts, [])

    def test_unknown_user_and_native_cannot_read(self):
        with self.assertRaises(m.Refusal): self.bridge.dispatch(321, {'action': 'list'})
        self.assertEqual(self.provider.list_calls, [])

    def test_recipient_injection_and_cross_owner_refused(self):
        for recipient in ['other@example.test', 'owner@example.test\r\nBcc: other@example.test', 'owner@example.test, other@example.test']:
            with self.assertRaises(m.Refusal): self.draft(to=recipient)

    def test_send_requires_exact_draft_and_owner_reference(self):
        draft = self.draft()
        for values in [{'payload_sha256': 'wrong', 'owner_request_ref': 'test'}, {'payload_sha256': draft['payload_sha256']}]:
            with self.assertRaises(m.Refusal): self.bridge.dispatch(123, {'action': 'send', 'operation_id': draft['id'], **values})
        self.assertEqual(self.provider.posts, [])

    def test_disable_preserves_draft(self):
        draft = self.draft(); self.policy['sending_enabled'] = False
        with self.assertRaises(m.Refusal): self.send(draft)
        self.assertEqual(self.bridge.operation(123, draft['id'])['state'], 'draft')

    def test_duplicate_send_returns_original_receipt(self):
        draft = self.draft(); first = self.send(draft); second = self.send(draft)
        self.assertEqual(first['receipt'], second['receipt']); self.assertEqual(len(self.provider.posts), 1)
        self.assertFalse(first['verification']['owner_acknowledged'])

    def test_uncertain_send_reconciles_after_restart_without_resend(self):
        draft = self.draft(); self.provider.fail_after_send = True
        with self.assertRaises(m.Refusal): self.send(draft)
        self.bridge.close(); self.bridge = m.Bridge(self.tmp.name, self.policy, self.provider)
        with self.assertRaises(m.Refusal): self.send(draft)
        result = self.bridge.dispatch(123, {'action': 'reconcile', 'operation_id': draft['id']})
        self.assertEqual(result['state'], 'sent'); self.assertEqual(len(self.provider.posts), 1)

    def test_unresolved_and_old_uncertain_operation_never_resends(self):
        draft = self.draft()
        with self.bridge.db: self.bridge.db.execute("UPDATE operations SET state='attempting',attempted=1 WHERE id=?", (draft['id'],))
        result = self.bridge.dispatch(123, {'action': 'reconcile', 'operation_id': draft['id']})
        self.assertEqual(result['state'], 'uncertain'); self.assertFalse(result['automatic_resend'])
        with self.assertRaises(m.Refusal): self.send(draft)
        self.assertEqual(self.provider.posts, [])

    def test_sent_readback_failure_does_not_replay(self):
        draft = self.draft(); self.provider.readback_fails = True
        first = self.send(draft); self.send(draft)
        self.assertEqual(first['state'], 'sent'); self.assertEqual(first['verification']['readback'], 'unknown')
        self.assertEqual(len(self.provider.posts), 1)

    def test_reply_keeps_subject_chain_and_identifies_new_agent(self):
        mid = '<incoming@example.test>'
        self.provider.messages[mid] = {'message_id': mid, 'thread_id': 'original-thread', 'from': 'Owner <owner@example.test>',
                                      'subject': 'Original subject', 'text': 'Earlier text', 'labels': ['received'], 'headers': {}}
        draft = self.draft(reply_to_message_id=mid, agent_name='Research')
        self.assertEqual(draft['reply_target'], {'message_id': mid, 'thread_id': 'original-thread', 'subject': 'Original subject'})
        self.assertNotIn('subject', draft['payload']); self.assertFalse(draft['payload']['reply_all'])
        self.assertEqual(draft['payload']['to'], ['owner@example.test']); self.assertIn('Research', draft['payload']['text'])
        self.assertIn('> Earlier text', draft['payload']['text']); self.assertIn('gmail_quote', draft['payload']['html'])
        result = self.send(draft)
        self.assertTrue(result['verification']['thread_matches']); self.assertTrue(result['verification']['reply_reference_matches'])

    def test_pagination_is_explicit_and_does_not_discard_older_mail(self):
        self.provider.pages = {None: {'messages': [{'message_id': str(i)} for i in range(30)], 'next_page_token': 'next'},
                               'next': {'messages': [{'message_id': 'older'}], 'next_page_token': None}}
        first = self.bridge.dispatch(123, {'action': 'list', 'limit': 30})
        second = self.bridge.dispatch(123, {'action': 'list', 'cursor': first['next_page_token']})
        self.assertEqual(len(first['messages']), 30); self.assertEqual(second['messages'][0]['message_id'], 'older')
        self.assertEqual(self.provider.posts, [])

    def test_html_only_subject_only_and_escaping(self):
        self.assertEqual(m.body_text({'subject': 'Only question'}), 'Only question')
        self.assertNotIn('secret-script', m.body_text({'html': '<script>secret-script</script><p>Question</p>'}))
        draft = self.draft(text='<img src="https://example.test/pixel">')
        self.assertIn('&lt;img', draft['payload']['html']); self.assertFalse(draft['payload']['track_opens'])

    def test_concurrent_send_has_one_provider_effect(self):
        draft = self.draft()
        def attempt():
            bridge = m.Bridge(self.tmp.name, self.policy, self.provider)
            try:
                return bridge.dispatch(123, {'action': 'send', 'operation_id': draft['id'],
                                             'payload_sha256': draft['payload_sha256'], 'owner_request_ref': 'synthetic'})
            except m.Refusal: return None
            finally: bridge.close()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool: list(pool.map(lambda _: attempt(), range(2)))
        self.assertEqual(len(self.provider.posts), 1)

    def test_older_draft_backup_cannot_replay_after_restart(self):
        draft = self.draft()
        backup = Path(self.tmp.name)/'before-send.sqlite3'
        import sqlite3
        target = sqlite3.connect(backup);self.bridge.db.backup(target);target.close()
        self.send(draft)
        self.bridge.close()
        for path in Path(self.tmp.name).glob('operations.sqlite3*'):path.unlink()
        backup.rename(Path(self.tmp.name)/'operations.sqlite3')
        self.bridge = m.Bridge(self.tmp.name, self.policy, self.provider, epoch='fresh-service-after-restore')
        with self.assertRaises(m.Refusal):self.send(draft)
        result = self.bridge.dispatch(123, {'action':'reconcile','operation_id':draft['id']})
        self.assertEqual(result['state'],'sent');self.assertEqual(len(self.provider.posts),1)

    def test_unsent_old_draft_needs_operator_and_preserves_operation(self):
        draft=self.draft();self.bridge.close()
        self.bridge=m.Bridge(self.tmp.name,self.policy,self.provider,epoch='after-restart')
        with self.assertRaises(m.Refusal):self.send(draft)
        req={'action':'reauthorize-restored-draft','operation_id':draft['id'],
             'payload_sha256':draft['payload_sha256'],'owner_request_ref':'synthetic-owner',
             'delivery_outcome_ref':'synthetic-known-unsent-checkpoint','confirmed_unsent':True}
        with self.assertRaises(m.Refusal):self.bridge.dispatch(0,req)
        self.bridge.dispatch(123,{'action':'reconcile','operation_id':draft['id']})
        with self.assertRaises(m.Refusal):self.bridge.dispatch(123,req)
        result=self.bridge.dispatch(0,req)
        self.assertEqual(result['id'],draft['id']);self.assertFalse(result['restoration_review_required'])
        self.send(draft);self.assertEqual(len(self.provider.posts),1)
        self.bridge.close();self.bridge=m.Bridge(self.tmp.name,self.policy,self.provider,epoch='another-restart')
        result=self.bridge.dispatch(123,{'action':'reconcile','operation_id':draft['id']})
        self.assertEqual(result['verification']['operator_confirmed_unsent'],
                         {'outcome_ref':'synthetic-known-unsent-checkpoint','owner_request_ref':'synthetic-owner'})


if __name__ == '__main__': unittest.main()
