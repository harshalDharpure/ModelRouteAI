"""Local HTTP interface."""
import json
import os
import socket
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .providers import forward
from .validation import validate

MAX_BODY = 64 * 1024
REQUEST_TIMEOUT_SECONDS = 10

class Handler(BaseHTTPRequestHandler):
    upstreams = ()
    def setup(self):
        super().setup()
        self.connection.settimeout(REQUEST_TIMEOUT_SECONDS)

    def log_message(self, format, *args):
        pass  # Do not log prompts or query strings.

    def reply(self, status, data):
        body = json.dumps(data).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Request-ID', uuid.uuid4().hex)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.reply(200, {'status': 'running', 'configured_upstreams': len(self.upstreams)}) if self.path == '/health' else self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        if self.path != '/v1/chat/completions':
            return self.reply(404, {'error': 'Not found'})
        if self.headers.get_content_type() != 'application/json':
            return self.reply(415, {'error': 'Content-Type must be application/json'})
        if self.headers.get('Transfer-Encoding'):
            return self.reply(400, {'error': 'Transfer-Encoding is not supported'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if length <= 0 or length > MAX_BODY:
                raise ValueError('Invalid request size')
            data = json.loads(self.rfile.read(length))
            validate(data)
        except (socket.timeout, TimeoutError):
            self.close_connection = True
            return self.reply(408, {'error': 'Request timed out'})
        except (ValueError, UnicodeDecodeError):
            return self.reply(400, {'error': 'Invalid request or unsupported options'})
        try:
            self.reply(200, forward(data, self.upstreams))
        except RuntimeError:
            self.reply(503, {'error': 'No provider available'})


def main():
    Handler.upstreams = tuple(x.strip() for x in os.environ.get('GATEWAY_UPSTREAMS', '').split(',') if x.strip())
    print('Experimental local gateway: http://127.0.0.1:8012', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8012), Handler).serve_forever()
