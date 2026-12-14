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
