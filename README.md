# ADAPT2US Cortex
**The intelligence and orchestration layer for an autonomous business workspace.**

Cortex coordinates planning, memory, departmental agents, event routing, policy, workflows, monitoring and software delivery. It is intended to operate independently or as the intelligence layer of ADAPT2US Workspace / OS.

## Quick start
Python 3.10+; current core has no third-party runtime dependencies.
```sh
python -m cortex
python -m unittest discover -s tests -v
python -m unittest discover -s deploy/tests -v
python deploy/plan.py deploy/targets.example.json
```
The demo plans a synthetic internal task. It does not send messages, spend money, run shell commands, or deploy anything. The deployment planner emits advisory plans; unverified targets intentionally return a nonzero exit code.

## Current capabilities
- Deterministic task policy and dependency ordering; approval and cost gates.
- Local SQLite event/task audit foundation, tenant-scoped.
- Read-only GitHub/Cloudflare inventory and deployment planning (imported generic ADAPT2US Deploy modules).
- Framework descriptor and upstream component register.

## Future work
Provider-neutral local-first AI, persistent memory and workflows, authenticated API, scoped product adapters, secure agent execution, centralized entitlements, dashboard, signed release evidence and controlled deployment. No claim of fully autonomous operation or production readiness. See docs/ARCHITECTURE.md and docs/PORTING.md.

This repository is publicly visible. Public visibility is not itself a license grant. The proposed open-source core license must be finalized by the owner; no third-party code was imported. Never commit private ADAPT2US source, customer records, production mappings or credentials.
