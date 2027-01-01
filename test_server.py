import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient

tmp = tempfile.TemporaryDirectory()
os.environ["DATABASE_URL"] = "sqlite:///" + Path(tmp.name,"test.db").as_posix()
os.environ["AI_ENABLED"] = "false"
import server

def tearDownModule():
    server.engine.dispose()
    tmp.cleanup()

class JobsTest(unittest.TestCase):
    client = TestClient(server.app)

    def test_dataset(self):
        data = self.client.get('/api/jobs').json()
        size, fields = (1000, 8) if server.SOURCE.name == "demo.jsonl" else (10000, 16)
        self.assertEqual(len(data), size)
        self.assertEqual(len(set(x['id'] for x in data)), size)
        self.assertEqual(len(set(x['field'] for x in data)), fields)

    def test_input(self):
        source = Path(tmp.name,'small.jsonl')
        first = server.SOURCE.read_text(encoding="utf-8-sig").splitlines()[0]
        source.write_text('bad\n{}\n'+first+'\n'+first, encoding="utf8")
        self.assertEqual(len(server.load_jobs(source)),1)

    def test_post(self):
        data = dict(job=next(iter(server.jobs)),title="공고",body="내용")
        self.assertEqual(self.client.post('/api/posts',json=dict(data,chart="bad")).status_code,422)
        post_id = self.client.post('/api/posts',json=data).json()
        url = f'/api/posts/{post_id}'
        self.assertEqual(self.client.post(url+'/comments',json={"body":" "}).status_code,422)
        self.client.post(url+'/comments',json={"body":"확인"})
        self.assertEqual(self.client.get(url).json()['comments'],["확인"])

    def test_no_key(self):
        self.assertEqual(self.client.post('/api/ai/edit',json={"text":"abc"}).status_code,503)

    @patch("server.httpx.post")
    def test_ai(self, call):
        for name in ('gemini','openai'):
            with patch.dict(os.environ,AI_ENABLED='true',AI_PROVIDER=name,OPENAI_API_KEY='mock',GEMINI_API_KEY='mock'):
                call.return_value.json.return_value={"choices":[{"message":{"content":"교정 결과"}}]}
                self.assertEqual(self.client.post('/api/ai/edit',json={"text":"글"}).json(),"교정 결과")
                call.return_value.json.return_value={}
                self.assertEqual(self.client.post('/api/ai/insight',json={"text":"집계"}).status_code,502)
