# Cortex architecture — brain-inspired coordination
The analogy is a software design metaphor, not a biological simulation.

- Executive: goal decomposition, prioritization, dependency graph and bounded plans.
- Memory: product/tenant-scoped context, provenance, retention and retrieval; local-first storage.
- Nervous system: typed events, idempotency, authenticated connectors and versioned product interfaces.
- Motor system: constrained execution agents with explicit permissions and approvals.
- Risk: deterministic policy, cost ceilings, audit, incident handling and revocation.
- Operations: departmental workflows for engineering, CRM, support, finance, administration and monitoring.
- Learning: evaluated feedback, reviewed workflow improvements, no self-modifying production policy.
- Deployment: GitHub/Cloudflare inventory, dry-run plans, release evidence, rollback and verified promotion.
- Provider layer: Lemonade/local models by default; optional authorized OpenAI/Gemini adapters, no paid fallback.

Cortex is independent from ADAPT2US AI (general intelligence product) and AI Builder (development environment), with compatible interfaces. Workspace is the integrated enterprise user experience. Product data must stay isolated; a common identity does not authorize cross-product access.

Current implementation is a deterministic local foundation. The account/billing, authenticated tenant identity, actual AI and execution adapters remain future work. A local caller-supplied tenant string is not an authentication mechanism. Never connect this demo directly to production tools or expose it as a public API.

## Human-brain-inspired system architecture

Cortex is the executive intelligence and coordination layer. ADAPT2US Workspace / OS is the operating environment (the body); authenticated integration interfaces form the nervous system; independently operable products and departmental services act as specialized organs. These are software design metaphors, not claims of biological equivalence or consciousness.

```mermaid
flowchart TD
    A[Business Owner / Authorized Supervisor] <--> B[ADAPT2US CORTEX]
    B --> C[Executive Decision Engine]
    B --> D[Memory and Knowledge]
    B --> E[Digital Nervous System]
    B --> F[Learning and Optimization]
    B --> G[Security and Risk Management]
    E --> H[Software Development]
    E --> I[Business Operations]
    E --> J[CRM and Marketing]
    E --> K[Finance and Accounting]
    E --> L[Customer Service]
    E --> M[Cloud Infrastructure]
    E --> N[Product Management]
    H --> O[GitHub and Codex]
    M --> P[Cloudflare]
    J --> Q[ADAPT2US CRM]
    N --> R[ADAPT2US Product Ecosystem]
    G --> S[Policy, Authorization and Approval Gates]
    D --> T[Product and Tenant Scoped Memory]
    F --> U[Measured Feedback and Reviewed Improvements]
```

### Brain analogy and engineering responsibilities

| Brain analogy | Cortex subsystem | Engineering responsibility |
|---|---|---|
| Prefrontal cortex | Executive engine | Goals, reasoning, task decomposition, prioritization, planning |
| Hippocampus | Memory engine | Knowledge, provenance, history and organizational context |
| Cerebellum | Automation engine | Reliable workflow execution and repetitive operations |
| Thalamus | Communications gateway | Typed events, routing, connector and product interoperability |
| Amygdala | Risk engine | Threat detection, policy checks, escalation and incident response |
| Hypothalamus | Operations engine | Resources, budgets, system health and stability |
| Nervous system | Integration framework | Authenticated product APIs, event delivery and communication |
| Neuroplasticity | Optimization engine | Evaluated learning and reviewed workflow improvements |
| Sensory system | Monitoring engine | Receives events, alerts and authorized business data |
| Motor system | Execution agents | Perform explicitly authorized, bounded tasks |

### Business departments

| Department | Target AI-managed responsibilities |
|---|---|
| Executive | Business planning and performance monitoring |
| Engineering | Build, test, maintain and release software |
| Sales | Opportunity management and customer relationships |
| Marketing | Authorized campaigns and content creation |
| Finance | Invoicing, reconciliation and financial reporting |
| Operations | Scheduling, dispatch and resource management |
| Customer service | Response preparation and issue resolution |
| IT | Infrastructure monitoring, maintenance and deployment |
| Administration | Documents, records and workflow management |
| Quality assurance | Testing, auditing, error detection and recovery |

### Closed-loop orchestration

```mermaid
flowchart LR
    A[Authorized Events and Goals] --> B[Context and Memory]
    B --> C[Executive Plan]
    C --> D{Deterministic Policy Gate}
    D -->|Allowed| E[Scoped Execution Adapter]
    D -->|Review required| F[Authorized Human Review]
    D -->|Denied| G[Block and Audit]
    F -->|Approved and revalidated| E
    F -->|Declined| G
    E --> H[Verify Result]
    H --> I[Record Evidence and Metrics]
    I --> B
    H --> J[Failure and Recovery]
    J --> C
```

This is a target design, not a claim of deployed autonomy. Low-risk authorized operations should be automated; significant financial, legal, security, production and external-communication decisions retain applicable approval controls. The local core currently plans and audits; it does not execute these departmental workflows.

## Product and commercial strategy

- **Cortex Community:** proposed self-hosted open-source orchestration core.
- **Cortex Business:** proposed managed automation for small and medium-sized businesses.
- **Cortex Enterprise:** proposed complete integration with ADAPT2US Workspace / OS.
- The proposed public-core license is MIT, pending owner confirmation and review of all included rights and dependencies.
- The proposed product host is cortex.adapt2us.com; no DNS or deployment is implied.
- Cortex is independently operable, not a replacement for ADAPT2US AI or AI Builder. Its deployment subsystem coordinates GitHub and Cloudflare using the official tooling, with no mandatory paid inference.
- Product access uses the ADAPT2US shared identity and entitlement contract; public source access, self-hosted licensing and hosted commercial subscriptions are distinct.

## Proposed module structure

```text
cortex/              deterministic core, executive policy, memory
agents/              scoped agent capabilities
orchestration/       task dependency and workflow coordination
automation/          scheduled and event-driven workflows
nervous-system/      typed integration and event contracts
departments/         departmental adapters
integrations/        GitHub, Cloudflare, Lemonade, optional AI providers
deploy/              existing deployment planner and inventory
security/            authorization, risk, audit and approval policy
learning/            evaluated feedback and reviewed optimization
monitoring/          health, telemetry and incident handling
dashboard/           branded operator experience
api/                 versioned service contract
sdk/                 reusable client interfaces
tests/               regression suites
docs/                architecture and provenance
```

The module tree above is a roadmap; only directories actually committed should be described as implemented.

## Independent Deploy product directive
Deploy is a distinct standalone engineering product; Cortex consumes its versioned capabilities but does not own its runtime. The existing Cortex deployment copy is a compatibility snapshot. Follow [the product boundary](DEPLOY_PRODUCT_BOUNDARY.md) for extraction, canonical ownership and integration. Do not introduce a mandatory Cortex dependency in Deploy.

## Recovered EIL brain architecture — consolidated responsibilities

The earlier EIL/Core Brain design is preserved here as a conceptual predecessor. Cortex owns orchestration, not the entire shared platform or every reasoning model.

```mermaid
flowchart TD
 A[Goals and authorized sensory signals] --> T[Thalamus - event intake]
 T --> P[Prefrontal - executive plan]
 H[Hippocampus - scoped memory] <--> P
 P --> B[Basal ganglia - capability selection]
 P --> R[Reasoning via ADAPT2US AI]
 B --> G{Risk and permission gate}
 R --> G
 G -->|Authorized| M[Motor - scoped capability adapter]
 G -->|Review| U[Human approval]
 G -->|Denied| X[Audit and stop]
 U --> G
 M --> C[Cerebellum - verify and recover]
 C --> H
 C --> S[Autonomic - resource and health management]
 M --> D[Deploy - engineering operations]
 M --> V[VELA - persistent missions]
 M --> E[Independent product APIs]
```
Keep the original local-first, resource-aware, independently operable products and understand/discover/compare/verify/execute/remember loop. Model provider routing belongs in ADAPT2US AI; release operations in Deploy. VELA mission coordination remains separately marketable, with shared orchestration boundaries to be tested. No biological simulation, unrestricted self-modification, cross-product data access or deployed autonomy is implied.
