# Open-source AI integration scope

Additive candidate register. No dependency installation, upstream import, live connector, data transfer or change to runtime behavior. Preserve existing standalone behavior, permissions, licensing and product ownership. Do not download or execute unreviewed code or weights. Use only explicitly authorized versioned adapters; all candidate versions/licenses/SBOM remain pending. Public distributions require separate review.

| Blueprint | Capability | Candidate upstream |
|---|---|---|
| G4/O4/C4 | Business planning and durable automation | [LangGraph](https://github.com/langchain-ai/langgraph); [Temporal](https://github.com/temporalio/temporal); [APScheduler](https://github.com/agronholm/apscheduler) |
| G5/C5/O5 | Independent runtime authorization | [Open Policy Agent](https://github.com/open-policy-agent/opa) |
| G3/C2 | Organization memory | [PostgreSQL](https://github.com/postgres/postgres); [pgvector](https://github.com/pgvector/pgvector) |
| G4/C4 | Typed events and feedback | [NATS](https://github.com/nats-io/nats-server); [OpenTelemetry](https://github.com/open-telemetry/opentelemetry-python); [Prometheus](https://github.com/prometheus/prometheus) |

G = Gemini; O = OpenAI; C = Claude. Each row is a target capability, not proof of implementation. Use synthetic fixtures, verify existing tests, isolate optional feature integration and document rollback. No automatic paid fallback.
