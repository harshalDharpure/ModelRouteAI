import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from gateway import Handler, forward, validate


class Upstream(BaseHTTPRequestHandler):
    requests = []
    def log_message(self, *args): pass
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.requests.append(data)
        body = json.dumps({'choices': [{'message': {'role': 'assistant', 'content': 'fixture response'}}]}).encode()
        self.send_response(200); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)


class GatewayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.upstream = ThreadingHTTPServer(('127.0.0.1', 0), Upstream)
        threading.Thread(target=cls.upstream.serve_forever, daemon=True).start()
        class TestHandler(Handler): pass
        TestHandler.upstreams = ('http://127.0.0.1:1/v1/chat/completions', f'http://127.0.0.1:{cls.upstream.server_port}/v1/chat/completions')
        cls.gateway = ThreadingHTTPServer(('127.0.0.1', 0), TestHandler)
        threading.Thread(target=cls.gateway.serve_forever, daemon=True).start()
        cls.url = f'http://127.0.0.1:{cls.gateway.server_port}/v1/chat/completions'

    @classmethod
    def tearDownClass(cls):
        for server in (cls.gateway, cls.upstream): server.shutdown(); server.server_close()

    def post(self, data):
        return urlopen(Request(self.url, data=json.dumps(data).encode(), headers={'Content-Type': 'application/json'}), timeout=3)

    def test_fallback_forwards_real_request(self):
        data = {'model': 'local-model', 'messages': [{'role': 'user', 'content': 'hello'}]}
        with self.post(data) as response: result = json.load(response)
        self.assertEqual(result['choices'][0]['message']['content'], 'fixture response')
        self.assertEqual(Upstream.requests[-1], data)

    def test_invalid_and_streaming_rejected(self):
        for data in ({'model': 'm', 'messages': []}, {'model': 'm', 'messages': [{'role': 'user', 'content': 'x'}], 'stream': True}):
            with self.assertRaises(HTTPError) as error: self.post(data)
            self.assertEqual(error.exception.code, 400)

    def test_content_type_required_and_request_id_returned(self):
        data = {'model': 'local-model', 'messages': [{'role': 'user', 'content': 'hello'}]}
        with self.post(data) as response:
            self.assertEqual(len(response.headers['X-Request-ID']), 32)
            self.assertEqual(response.headers['X-Content-Type-Options'], 'nosniff')
        request = Request(self.url, data=json.dumps(data).encode(), headers={'Content-Type': 'text/plain'})
        with self.assertRaises(HTTPError) as error: urlopen(request, timeout=3)
        self.assertEqual(error.exception.code, 415)

    def test_oversized_request_rejected(self):
        data = {'model': 'm', 'messages': [{'role': 'user', 'content': 'x' * 70000}]}
        with self.assertRaises(HTTPError) as error: self.post(data)
        self.assertEqual(error.exception.code, 400)

    def test_no_provider_is_not_a_fake_answer(self):
        with self.assertRaises(RuntimeError): forward({'model': 'm'}, ())

    def test_invalid_message(self):
        with self.assertRaises(ValueError): validate({'model': 'm', 'messages': [{'role': 'tool', 'content': 'x'}]})
        with self.assertRaises(ValueError): validate({'model': 'm', 'messages': [{'role': [], 'content': 'x'}]})

    def test_invalid_upstream_is_skipped(self):
        response = forward({'model': 'm'}, ('not-a-url', f'http://127.0.0.1:{self.upstream.server_port}/v1/chat/completions'))
        self.assertTrue(response['choices'])

    def test_upstream_client_error_does_not_trigger_fallback(self):
        class Reject(BaseHTTPRequestHandler):
            def log_message(self, *args): pass
            def do_POST(self):
                self.rfile.read(int(self.headers['Content-Length']))
                self.send_response(400); self.end_headers()
        server = ThreadingHTTPServer(('127.0.0.1', 0), Reject)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            before = len(Upstream.requests)
            with self.assertRaises(RuntimeError):
                forward({'model': 'm'}, (f'http://127.0.0.1:{server.server_port}/', f'http://127.0.0.1:{self.upstream.server_port}/'))
            self.assertEqual(len(Upstream.requests), before)
        finally:
            server.shutdown(); server.server_close()

if __name__ == '__main__': unittest.main()
