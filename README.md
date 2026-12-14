# ModelRouteAI

ModelRouteAI explores how an application can choose between inference backends and handle a provider becoming unavailable. It includes a public routing simulation and a separate experimental gateway you can run locally.

> **Status:** [Try the live simulation](https://inferos-alpha.vercel.app/). It uses fictional backend availability; it does not run a model or measure hardware.

## Run locally

Requires Python 3.10 or newer and no external dependencies. Run `python app.py`, then open http://127.0.0.1:8000. Run `python -m unittest -v` for the scenario tests.

## Async gateway experiment

An experimental FastAPI service can forward a non-streaming text chat request to a local Ollama server at `127.0.0.1:11434`. The server and a model must already be installed and running. This integration has been tested with a controlled HTTP fixture, not with an actual model. The gateway has no authentication and must only be bound to a trusted local interface.

The current async gateway structure is:

```text
src/modelroute/
    main.py                Application startup and health route
    schemas.py             Chat request validation
    api/chat.py            Chat endpoint
    providers/ollama.py    Local provider adapter
tests/
    test_async_gateway.py  API and provider fixture tests
docs/
    research.md            Reference material
    security.md            Security boundaries and gaps
```

The larger proposed architecture is a roadmap. Routing policies, streaming, authentication, persistent storage and the operations dashboard have not yet been built.

Create a virtual environment and install the dependencies on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m uvicorn modelroute.main:app --host 127.0.0.1 --port 8013
```

In another PowerShell window, using the name of a model you have installed in Ollama:

```powershell
$body = @{model='your-installed-model'; messages=@(@{role='user'; content='Hello'})} | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8013/v1/chat/completions -ContentType 'application/json' -Body $body
```

The async endpoint accepts only `model`, text `messages` and `stream: false`; unsupported fields are rejected. It has no streaming, API keys, quotas, routing policies, database, tenant isolation or production monitoring. `/health/live` reports that the process is running, not that the model provider is ready. To run all tests, use `.\.venv\Scripts\python.exe -m unittest -v`.

## Experimental local chat gateway

`gateway.py` is a separate, local-only experiment alongside the original routing simulator. It forwards text-only, non-streaming chat completion requests to administrator-configured OpenAI-compatible HTTP endpoints, trying them in order when a provider fails. It does not generate answers by itself. An upstream model server must already be running; no provider is configured by default.

The gateway code is organized by responsibility under `src/inference_gateway/`: `api.py` handles HTTP, `validation.py` checks requests, and `providers.py` forwards requests and handles fallback. `gateway.py` remains the local entry point, and `tests/test_gateway.py` exercises the components through local HTTP fixtures. The existing demo remains separate.

```text
src/inference_gateway/  Gateway HTTP, validation and providers
tests/                  Automated demo and gateway tests
docs/                   Research notes and security boundaries
api/                    Serverless handler for the existing public demo
gateway.py              Local gateway entry point
app.py                  Local simulator entry point
```

In PowerShell, for a trusted local model server serving the chat endpoint:

```powershell
$env:GATEWAY_UPSTREAMS = 'http://127.0.0.1:8001/v1/chat/completions'
python gateway.py
```

In another PowerShell window:

```powershell
$body = @{model='your-local-model'; messages=@(@{role='user'; content='Hello'})} | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8012/v1/chat/completions -ContentType 'application/json' -Body $body
```

Separate upstream URLs with commas to enable ordered fallback. The service binds to loopback, has no client authentication, and must not be exposed to an untrusted network. Configure upstream URLs only from trusted sources. Requests and responses are bounded in size; provider connections time out after five seconds. Client errors other than 429 stop fallback. A provider may process a request before a timeout triggers fallback, so repeated inference and costs are possible. The tests use a local fixture HTTP server; no real model has been verified.

The gateway requires JSON requests, rejects transfer-encoded bodies, limits incoming request size and sets a socket timeout. Each response includes an `X-Request-ID` for client-side correlation. See [security boundaries and failure scenarios](docs/security.md).

This is not a production gateway. Streaming, credentials, TLS configuration, cancellation, rate limits, quotas, caching, circuit breakers, provider health checks, token accounting, metrics and performance benchmarks are not implemented. See [research notes](docs/research.md).

The public handler supports only predefined fictional scenarios. It stores no data and performs no external actions. On 13 December 2026, the public page and both predefined backend scenarios were checked. This is not a production system.

## What to show an interviewer

1. Open the live demo and run **CPU-only environment**.
2. Switch to **GPU-capable environment** and compare the returned result.
3. Explain the trade-offs: Routing simulator only: no model inference, GPU telemetry, throughput measurement, or actual resource reservation.

## How the demo works

The page calls a Python function using one of two predefined scenarios. The function performs the calculation or policy check and returns the result as JSON; the page displays that response. No customer data or external service is involved.

```mermaid
flowchart LR
    A[Choose fictional scenario] --> B[Python demo function]
    B --> C[Computed result]
    C --> D[Review result and limitations]
```

<!-- ecosystem-links:start -->
## Explore the ecosystem

[Live portfolio](https://enterprise-ai-portfolio.vercel.app/) · [GitHub profile](https://github.com/harshalDharpure)

The portfolio is live. Individual project repositories may be prototypes or plans; consult each README for its actual status.

### Projects

- [BankFlow AI: Banking Workflow Assistant](https://github.com/harshalDharpure/bankos-ai)
- [CreditRisk AI: Lending Risk Explorer](https://github.com/harshalDharpure/creditmind)
- [FraudWatch AI: Transaction Monitoring](https://github.com/harshalDharpure/fraudgraph)
- [DocuExtract AI: Document Field Extraction](https://github.com/harshalDharpure/docutrust)
- [BankAssist AI: Banking FAQ & Support](https://github.com/harshalDharpure/omnibank)
- [BankConnect AI: Transfer Recovery Simulator](https://github.com/harshalDharpure/corebank-nexus)
- [ModelRoute AI: Inference Routing Simulator](https://github.com/harshalDharpure/ModelRouteAI)
- [ModelTrain AI: Model Training Playground](https://github.com/harshalDharpure/modelforge)
- [EvalGuard AI: Response Evaluation](https://github.com/harshalDharpure/evalops)
- [PromptShield AI: AI Security Checks](https://github.com/harshalDharpure/sentinel-ai)
- [DeployGuard AI: Release Security Checks](https://github.com/harshalDharpure/secureship-ai)
- [QualityGate AI: Release Readiness](https://github.com/harshalDharpure/qualitygrid)
- [FallWatch AI: Wearable Impact Research](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryMonitor AI: Equipment Alert Simulator](https://github.com/harshalDharpure/factorybrain)
- [WorkplaceSearch AI: Document Search](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
