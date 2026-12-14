"""Opt-in AI planning bridge; never executes model-proposed actions."""
def propose_text(prompt, *, model, gateway, authorize):
    if not callable(authorize) or authorize("cortex", "ai.plan") is not True:
        raise PermissionError("Planning capability not approved")
    if not isinstance(prompt, str) or not 1 <= len(prompt) <= 16000:
        raise ValueError("Invalid planning request")
    result = gateway("lemonade", model, [{"role":"user","content":prompt}])
    if result.get("execution") != "none" or not isinstance(result.get("content"), str):
        raise ValueError("Unexpected AI output")
    return {"proposal":result["content"], "execution":"none", "requires_policy_review":True}
