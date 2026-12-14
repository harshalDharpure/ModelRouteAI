import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
try:
    import httpx
    from fastapi.testclient import TestClient
    from modelroute.main import create_app
except ImportError:
    httpx = None

@unittest.skipIf(httpx is None, 'Install requirements.txt to test the async gateway')
class AsyncGatewayTests(unittest.TestCase):
    def test_forwards_to_local_provider_and_returns_answer(self):
        seen = []
        def upstream(request):
            seen.append(json.loads(request.content))
            return httpx.Response(200, json={'choices':[{'message':{'role':'assistant','content':'fixture'}}]})
        with TestClient(create_app(httpx.MockTransport(upstream))) as client:
            response = client.post('/v1/chat/completions', json={'model':'example','messages':[{'role':'user','content':'hello'}]})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['choices'][0]['message']['content'], 'fixture')
        self.assertEqual(seen[0]['messages'][0]['content'], 'hello')

    def test_unavailable_and_invalid_inputs(self):
        def upstream(request): return httpx.Response(503)
        with TestClient(create_app(httpx.MockTransport(upstream))) as client:
            self.assertEqual(client.get('/health/live').status_code, 200)
            self.assertEqual(client.post('/v1/chat/completions', json={'model':'m','messages':[{'role':'user','content':'hi'}]}).status_code, 503)
            self.assertEqual(client.post('/v1/chat/completions', json={'model':'m','messages':[]}).status_code, 422)
            self.assertEqual(client.post('/v1/chat/completions', json={'model':'m','messages':[{'role':'user','content':'hi'}], 'stream':True}).status_code, 422)

if __name__ == '__main__': unittest.main()
