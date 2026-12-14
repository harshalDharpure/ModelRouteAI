"""Send chat requests to an operator-configured local OpenAI-compatible server."""
import json
import httpx

MAX_RESPONSE = 2 * 1024 * 1024

class ProviderUnavailable(Exception):
    pass

async def complete(client: httpx.AsyncClient, endpoint: str, payload: dict) -> dict:
    try:
        async with client.stream('POST', endpoint, json=payload) as response:
            if response.status_code != 200:
                raise ProviderUnavailable('Provider did not accept the request')
            parts = bytearray()
            async for chunk in response.aiter_bytes():
                parts.extend(chunk)
                if len(parts) > MAX_RESPONSE:
                    raise ProviderUnavailable('Provider response exceeded limit')
            result = json.loads(parts)
            if not isinstance(result, dict) or not isinstance(result.get('choices'), list) or not result['choices']:
                raise ProviderUnavailable('Invalid provider response')
            return result
    except (httpx.HTTPError, ValueError) as exc:
        raise ProviderUnavailable('Provider unavailable or returned invalid JSON') from exc
