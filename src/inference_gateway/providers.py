"""Provider forwarding and fallback."""
import json
import socket
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, HTTPRedirectHandler

MAX_RESPONSE = 2 * 1024 * 1024

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def forward(data, upstreams, timeout=5):
    """Send to configured providers in order. Return the first valid JSON response."""
    payload = json.dumps(data).encode('utf-8')
    opener = build_opener(NoRedirect())
    for url in upstreams:
        try:
            request = Request(url, data=payload, headers={'Content-Type': 'application/json'}, method='POST')
            with opener.open(request, timeout=timeout) as response:
                raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                continue
            answer = json.loads(raw)
            if isinstance(answer, dict) and isinstance(answer.get('choices'), list) and answer['choices']:
                return answer
        except HTTPError as error:
            # Retry only transient responses; do not multiply a rejected request.
            if 400 <= error.code < 500 and error.code != 429:
                raise RuntimeError('Provider rejected request') from error
        except (URLError, TimeoutError, socket.timeout, ValueError, OSError):
            continue
    raise RuntimeError('No configured provider returned a valid response')

