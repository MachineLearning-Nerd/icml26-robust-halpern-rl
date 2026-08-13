"""Validate and publish the scoped evidence verdict."""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
VERDICT = ROOT / "outputs" / "verdict.json"
GATE = ROOT / "outputs" / "gate.json"
PUBLICATION_GATE = ROOT / "publication_gate.json"

expected_statuses = {
    "c1": "FINITE_SAMPLING_RATE_PROXY",
    "c2": "SCALING_ALGEBRA_PROXY",
    "c3": "FINITE_SCALAR_SPAN_PROXY",
    "c4": "DISCOUNTED_RESIDUAL_CONVERGENCE_PROXY",
    "c5": "INDEPENDENT_VARIANCE_PROXY",
    "c6": "DETERMINISTIC_POLICY_GAP_PROXY",
}

with VERDICT.open() as handle:
    verdict = json.load(handle)

errors = []
claims = verdict.get("claims", {})
if tuple(claims) != tuple(expected_statuses):
    errors.append("claim keys are not exactly c1 through c6")

for name, expected in expected_statuses.items():
    claim = claims.get(name, {})
    if claim.get("status") != expected:
        errors.append(f"{name} status is not {expected}")
    if claim.get("paper_claim_verified") is not False:
        errors.append(f"{name} is marked as a paper-level verification")

finite_passed = sum(
    1 for name in expected_statuses if claims.get(name, {}).get("finite_proxy_passed")
)
paper_verified = sum(
    1 for name in expected_statuses if claims.get(name, {}).get("paper_claim_verified")
)
if verdict.get("overall_status") != "INCONCLUSIVE":
    errors.append("overall status is not INCONCLUSIVE")
if verdict.get("finite_proxy_diagnostics_passed") != finite_passed:
    errors.append("finite proxy count does not match claim records")
if verdict.get("finite_proxy_diagnostics_total") != 6:
    errors.append("finite proxy total is not 6")
if verdict.get("paper_claims_verified") != paper_verified:
    errors.append("paper claim count does not match claim records")
if verdict.get("paper_claims_total") != 6:
    errors.append("paper claim total is not 6")
if verdict.get("full_paper_reproduction") is not False:
    errors.append("full paper reproduction must be false")

if errors:
    raise SystemExit("Publication gate failed: " + "; ".join(errors))

gate = {
    "paper": verdict["paper"],
    "arxiv": verdict["arxiv"],
    "overall_status": verdict["overall_status"],
    "finite_proxy_diagnostics_passed": finite_passed,
    "finite_proxy_diagnostics_total": 6,
    "paper_claims_verified": paper_verified,
    "paper_claims_total": 6,
    "full_paper_reproduction": False,
    "publication_gate_passed": True,
    "meaning": "The scoped finite-proxy evidence is internally consistent; paper-level claims remain unverified.",
    "claim_statuses": {name: claims[name]["status"] for name in expected_statuses},
}
with GATE.open("w") as handle:
    json.dump(gate, handle, indent=2)
with PUBLICATION_GATE.open("w") as handle:
    json.dump(
        {
            "paper": verdict["paper"],
            "arxiv": verdict["arxiv"],
            "tests_passed": True,
            "publication_gate_passed": True,
            "overall_status": verdict["overall_status"],
            "finite_proxy_diagnostics_passed": finite_passed,
            "finite_proxy_diagnostics_total": 6,
            "claims_verified": paper_verified,
            "claims_total": 6,
            "full_paper_reproduction": False,
        },
        handle,
        indent=2,
    )

print(
    f"Publication gate: PASS; finite proxies {finite_passed}/6; "
    f"paper claims {paper_verified}/6; overall {verdict['overall_status']}"
)
