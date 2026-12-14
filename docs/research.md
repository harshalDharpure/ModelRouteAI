# Research notes: local inference gateway

- [vLLM OpenAI-compatible server](https://docs.vllm.ai/en/stable/serving/openai_compatible_server/): documents the chat completions endpoint. The local proxy forwards a limited text-only subset; compatibility with a running vLLM instance has not been tested.
- [OWASP API Security Top 10](https://api-security.owasp.org/): identifies unrestricted resource consumption as an API risk. The prototype bounds request and response bodies and upstream timeouts, but lacks rate limits and authentication and must remain local.
- [Python urllib.request](https://docs.python.org/3/library/urllib.request.html): documents HTTP requests and timeout configuration used by the standard-library implementation.
- [Ollama OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility): documents the local chat completions endpoint. The async gateway targets the documented loopback address, but a real Ollama integration has not yet been verified.
- [HTTPX async support](https://www.python-httpx.org/async/): describes asynchronous clients and streaming response reads, used to bound the async provider response.

Further work: compare established gateway implementations, review relevant research and licensing, verify provider compatibility, and measure real latency and throughput before drawing performance conclusions.
