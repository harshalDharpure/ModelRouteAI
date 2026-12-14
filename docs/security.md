# Security boundaries and failure scenarios

The gateway is an experimental local-only service, not a production security boundary. It binds to `127.0.0.1` and does not authenticate clients. Other processes on the same machine can submit requests. Only use it on a trusted machine and with model servers and URLs controlled by the operator.

The separate FastAPI experiment must also be bound to loopback. It has no authentication, rate limits or request body size limit before JSON parsing. Its provider destination is fixed to the local Ollama endpoint. Do not expose it publicly.

Requests must use `application/json`; transfer-encoded bodies are rejected. The service limits the declared request body to 64 KiB and upstream response reads to 2 MiB, and applies socket timeouts. These controls reduce some accidental resource use; they are not rate limits, concurrency limits, authentication or a defense against every denial-of-service scenario.

Provider URLs are configured by the operator, not passed in client requests. Redirects are disabled. Requests and prompts are not written to application access logs. A random response request ID helps a client identify a request, but no tracing backend exists.

Fallback is attempted after connection failures, 429 responses and server errors. A non-429 client error stops fallback. An upstream may have processed a request before a timeout, so fallback can produce duplicate work or charges. Responses from upstreams are only checked for a non-empty `choices` list; their full schema and safety are not verified.

Before exposing a service like this to other users, it needs authentication, authorization, rate and concurrency limits, per-tenant controls, a reviewed production server, secret management, TLS, observability, tested provider integrations and an independent security review.
