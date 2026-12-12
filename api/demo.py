import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlsplit
from demo import run

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            choices = parse_qs(urlsplit(self.path).query).get('case', [])
            if len(choices) != 1: raise ValueError('Select one predefined scenario')
            data = run(choices[0]); status = 200
        except ValueError as error:
            data = {'error': str(error)}; status = 400
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)
