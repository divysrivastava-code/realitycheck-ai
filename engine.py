"""Evidence ledger and conservative decision gates; no invented confidence score."""
def assess(claims, budget, estimated_cost, hours_available, hours_required):
    if min(budget, estimated_cost, hours_available, hours_required) < 0:
        raise ValueError("Resources cannot be negative")
    if not claims:
        return {"verdict":"insufficient evidence","blockers":["No claims supplied"],"unresolved":[]}
    blockers = []
    if estimated_cost > budget:
        blockers.append("Estimated cost exceeds budget")
    if hours_required > hours_available:
        blockers.append("Estimated effort exceeds available time")
    unresolved = []
    for c in claims:
        status = c.get("status","unknown")
        if status not in ("supported","contradicted","unknown"):
            raise ValueError("Unknown claim status")
        if c.get("critical") and status == "contradicted" and c.get("source") and c.get("rationale"):
            blockers.append("Critical claim contradicted: " + c["claim"])
        elif status != "supported" or not c.get("source") or not c.get("rationale"):
            unresolved.append(c["claim"])
    verdict = "revise or avoid" if blockers else "validate first" if unresolved else "proceed to small pilot"
    return {"verdict":verdict,"blockers":blockers,"unresolved":unresolved,"claims":claims,"warning":"Evidence labels and estimates are supplied by the user, not independently verified. A pilot is not a guarantee."}
