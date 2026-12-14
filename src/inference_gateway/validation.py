"""Chat request validation."""

def validate(data):
    if not isinstance(data, dict) or set(data) - {'model', 'messages', 'stream'}:
        raise ValueError('Only model, messages and stream are supported')
    if not isinstance(data.get('model'), str) or not data['model'].strip():
        raise ValueError('model must be a non-empty string')
    if data.get('stream', False) is not False:
        raise ValueError('Streaming is not supported')
    messages = data.get('messages')
    if not isinstance(messages, list) or not 1 <= len(messages) <= 100:
        raise ValueError('messages must contain 1 to 100 messages')
    for msg in messages:
        if not isinstance(msg, dict) or set(msg) != {'role', 'content'} or not isinstance(msg['role'], str) or msg['role'] not in ('system', 'user', 'assistant') or not isinstance(msg['content'], str):
            raise ValueError('Each message needs a valid role and text content')

