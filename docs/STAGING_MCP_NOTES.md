# Staging notes — MCP and durable persistence

Orchestration and Adaptive Brain remain here.

MCP tool contract, StagingAgent, and persistence patterns (DO / KV / R2 / D1) are defined in `adapt2us-platform`:
- `runtime/mcp_adapter.mjs`
- `docs/MCP_AND_DURABLE_PERSISTENCE.md`

Orchestration can treat MCP tool calls as gated steps that still require Sentinel approval.

Status: staging-candidate. Fail-closed.
