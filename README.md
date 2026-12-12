# InferOS

Explore an illustrative model routing decision for available hardware.

> **Status: live interview prototype.** [Open the demo](https://inferos-alpha.vercel.app/). Routing simulator only: no model inference, GPU telemetry, throughput measurement, or actual resource reservation.

## Run locally

Requires Python 3.10 or newer and no external dependencies. Run `python app.py`, then open http://127.0.0.1:8000. Run `python -m unittest -v` for the scenario tests.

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

- [BankOS AI](https://github.com/harshalDharpure/bankos-ai)
- [CreditMind](https://github.com/harshalDharpure/creditmind)
- [FraudGraph](https://github.com/harshalDharpure/fraudgraph)
- [DocuTrust](https://github.com/harshalDharpure/docutrust)
- [OmniBank](https://github.com/harshalDharpure/omnibank)
- [CoreBank Nexus](https://github.com/harshalDharpure/corebank-nexus)
- [InferOS](https://github.com/harshalDharpure/inferos)
- [ModelForge](https://github.com/harshalDharpure/modelforge)
- [EvalOps](https://github.com/harshalDharpure/evalops)
- [SentinelAI](https://github.com/harshalDharpure/sentinel-ai)
- [SecureShip AI](https://github.com/harshalDharpure/secureship-ai)
- [QualityGrid](https://github.com/harshalDharpure/qualitygrid)
- [HealthGuard AI](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryBrain](https://github.com/harshalDharpure/factorybrain)
- [EnterpriseMind](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
