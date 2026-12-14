"""Fail-closed planning policy. This module never executes actions."""
from dataclasses import dataclass

SAFE = frozenset({"internal_plan", "local_summary", "read_only_inventory", "draft"})
REVIEW = frozenset({"external_message", "financial_action", "legal_action", "production_deploy", "security_change", "data_export"})

@dataclass(frozen=True)
class Task:
    id: str
    tenant: str
    capability: str
    cost_cents: int = 0
    depends_on: tuple[str, ...] = ()

def evaluate(task: Task, tenant: str, grants: frozenset[str]) -> str:
    if not tenant or task.tenant != tenant or not task.id or task.capability not in grants:
        return "blocked"
    if type(task.cost_cents) is not int or task.cost_cents != 0:
        return "blocked"
    if task.capability in REVIEW:
        return "requires_review"
    return "plan_only" if task.capability in SAFE else "blocked"

def order(tasks: list[Task], tenant: str) -> list[Task]:
    indexed = {t.id:t for t in tasks}
    if len(indexed) != len(tasks) or any(not t.id or t.tenant != tenant for t in tasks):
        raise ValueError("Duplicate task or invalid tenant")
    pending, finished, result = dict(indexed), set(), []
    while pending:
        ready = sorted(k for k,t in pending.items() if set(t.depends_on) <= finished)
        if not ready:
            raise ValueError("Missing dependency or cycle")
        for k in ready:
            result.append(pending.pop(k))
            finished.add(k)
    return result
