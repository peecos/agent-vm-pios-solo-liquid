"""Authenticated automatic reply, duplicate/recovery and CLI handoff boundaries."""
import copy
import datetime as dt
import importlib.util
from pathlib import Path
import tempfile
import time
import unittest
import uuid
from unittest.mock import patch
import mailbridge as m
import mail_replies as r
from test_mailbridge import FakeProvider


class AutoTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.provider=FakeProvider();self.now=time.time()
        self.policy={'inbox':'agents@example.test','allowed_uids':[123,456],'allowed_recipients':['owner@example.test','second@example.test'],
            'sending_enabled':True,'automatic_reply':{'enabled':True,'uid':456,'agent_name':'Personal Assistant',
             'owner_request_ref':'actual-synthetic-owner-activation','activated_at':self.now-1}}
        self.message={'message_id':'<incoming@example.test>','thread_id':'thread-a','from':'Owner <owner@example.test>',
            'subject':'Hello','text':'Please answer this question.','headers':{},'labels':['received'],
            'created_at':dt.datetime.now(dt.timezone.utc).isoformat(),
            'authentication_results':{'dkim':'pass','dkim_domain':'example.test','dmarc':'pass','dmarc_domain':'example.test'},
            'agent_armor':{'status':'complete','verdict':'clear'}}
        self.provider.messages[self.message['message_id']]=self.message
        self.bridge=m.Bridge(Path(self.tmp.name)/'bridge',self.policy,self.provider)
        self.calls=[];self.sessions=[]
        config={'state':str(Path(self.tmp.name)/'worker'),'hourly_limit':12,'daily_limit':50,
                'agent_name':'Personal Assistant','owner_request_ref':'actual-synthetic-owner-activation'}
        def rpc(req):
            try:return self.bridge.dispatch(456,req)
            except m.Refusal as e:raise r.Held(str(e)) from None
        def model(config,message,session,directory):
            self.calls.append(message['message_id']);self.sessions.append(session)
            return 'This is the answer.',session or str(uuid.uuid4())
        self.worker=r.Worker(config,rpc,model)
    def tearDown(self):self.worker.close();self.bridge.close();self.tmp.cleanup()
    def process(self):return self.worker.process(self.message['message_id'],self.policy['inbox'])
    def test_authenticated_reply_attribution_and_exact_recipient(self):
        self.assertEqual(self.process(),'sent');self.assertEqual(len(self.calls),1)
        payload=self.provider.posts[0][1]
        self.assertEqual(payload['to'],['owner@example.test']);self.assertFalse(payload['reply_all'])
        self.assertEqual(payload['headers']['Auto-Submitted'],'auto-replied');self.assertIn('Personal Assistant',payload['text'])
    def test_untrusted_authentication_header_never_substitutes(self):
        self.message['authentication_results']={};self.message['headers']={'Authentication-Results':'dkim=pass; dmarc=pass'}
        self.assertEqual(self.process(),'ineligible');self.assertEqual(self.calls,[])
    def test_alignment_and_sender_allowlist(self):
        for change in [{'from':'other@example.test'},{'authentication_results':{'dkim':'pass','dkim_domain':'evil.test'}}]:
            original=copy.deepcopy(self.message);self.message.update(change)
            self.assertEqual(self.process(),'ineligible');self.message.clear();self.message.update(original)
        self.assertEqual(self.provider.posts,[])
    def test_loop_spam_pending_and_security_review_refused(self):
        for change in [{'headers':{'Auto-Submitted':'auto-replied'}},{'headers':{'List-Id':'list'}},
                       {'labels':['received','spam']},{'agent_armor':{'status':'pending'}},
                       {'agent_armor':{'status':'complete','verdict':'review'}}]:
            original=copy.deepcopy(self.message);self.message.update(change)
            self.assertEqual(self.process(),'ineligible');self.message.clear();self.message.update(original)
        self.assertEqual(self.calls,[])
    def test_old_and_sender_date_spoof_refused(self):
        self.message['created_at']=dt.datetime.fromtimestamp(self.now-60,dt.timezone.utc).isoformat()
        self.message['timestamp']=dt.datetime.now(dt.timezone.utc).isoformat()
        self.assertEqual(self.process(),'ineligible');self.assertEqual(self.calls,[])
    def test_worker_cannot_send_new_conversation_or_read_unchecked(self):
        for req in [{'action':'read','message_id':self.message['message_id']},
                    {'action':'draft','operation_id':str(uuid.uuid4()),'agent_name':'Personal Assistant','execution_ref':'test','work_ref':'test','to':'owner@example.test','subject':'No','text':'No'}]:
            with self.assertRaises(m.Refusal):self.bridge.dispatch(456,req)
    def test_duplicate_message_one_model_and_send(self):
        self.assertEqual(self.process(),'sent');self.assertEqual(self.process(),'already_recorded')
        self.assertEqual(len(self.calls),1);self.assertEqual(len(self.provider.posts),1)
    def test_unknown_send_retains_claim_no_replay(self):
        self.provider.fail_after_send=True
        self.assertEqual(self.process(),'held');self.assertEqual(self.process(),'already_recorded')
        self.assertEqual(len(self.calls),1);self.assertEqual(len(self.provider.posts),1)
        oid=r.operation_id(self.policy['inbox'],self.message['message_id'])
        result=self.bridge.dispatch(456,{'action':'reconcile','operation_id':oid})
        self.assertEqual(result['state'],'sent');self.assertEqual(len(self.provider.posts),1)
    def test_crash_claim_and_old_worker_restore_do_not_replay(self):
        self.assertEqual(self.process(),'sent')
        # Lost worker ledger still cannot create another operation in connector.
        with self.worker.db:self.worker.db.execute('DELETE FROM jobs')
        self.assertEqual(self.process(),'held');self.assertEqual(len(self.provider.posts),1)
    def test_rate_limit_before_model(self):
        self.worker.config['hourly_limit']=0
        self.assertEqual(self.process(),'rate_limited');self.assertEqual(self.calls,[])
    def test_same_thread_resumes_and_other_sender_is_separate(self):
        self.assertEqual(self.process(),'sent');self.assertIsNone(self.sessions[0])
        for i,sender in [(2,'owner@example.test'),(3,'second@example.test')]:
            self.message=copy.deepcopy(self.message);self.message.update(message_id=f'<incoming{i}@example.test>',**{'from':sender})
            self.provider.messages[self.message['message_id']]=self.message
            self.assertEqual(self.process(),'sent')
        self.assertIsNotNone(self.sessions[1]);self.assertIsNone(self.sessions[2])
    def test_auth_revocation_between_model_and_send_is_checked(self):
        def model(*args):
            self.message['authentication_results']={};return 'Answer',str(uuid.uuid4())
        self.worker.model=model
        self.assertEqual(self.process(),'held');self.assertEqual(self.provider.posts,[])
    def test_owner_reference_and_operation_identity_enforced(self):
        self.worker.config['owner_request_ref']='made-up-authority'
        self.assertEqual(self.process(),'held');self.assertEqual(self.provider.posts,[])
    def test_disable_holds_auto_but_preserves_manual(self):
        self.policy['automatic_reply']['enabled']=False
        self.assertEqual(self.process(),'ineligible');self.assertEqual(self.calls,[])
        self.assertFalse(self.bridge.dispatch(123,{'action':'status'})['automatic_replies'])


if __name__=='__main__':unittest.main()
