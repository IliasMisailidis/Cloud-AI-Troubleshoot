
"""Enterprise Agentic AIOps Policy Engine.

Initial implementation: simulation only, deny by default.
"""

from dataclasses import dataclass
from enum import Enum


class PolicyDecision(str, Enum):
    DENY = "DENY"
    ALLOW = "ALLOW"
    REQUIRE_AUTH = "REQUIRE_AUTH"
    REQUIRE_APPROVAL = "REQUIRE_APPROVAL"


@dataclass(frozen=True)
class PolicyRequest:
    target: str
    action: str
    requested_by: str
    correlation_id: str


@dataclass(frozen=True)
class PolicyResult:
    decision: PolicyDecision
    reason: str
    correlation_id: str



def evaluate_policy(request: PolicyRequest) -> PolicyResult:
    """Evaluate a request using the validated policy configuration."""

    try:
        config = load_policy_config()
    except (OSError, ValueError, TypeError):
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Policy configuration unavailable or invalid",
            correlation_id=request.correlation_id,
        )

    return PolicyResult(
        decision=PolicyDecision.DENY,
        reason=(
            f"Default deny policy enforced "
            f"(version {config['policy_version']})"
        ),
        correlation_id=request.correlation_id,
    )


def load_policy_config() -> dict:
    """Load and validate the initial deny-only policy configuration."""

    import json
    from pathlib import Path

    config_path = Path(__file__).resolve().with_name("policies.json")

    with config_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    if not isinstance(config, dict):
        raise ValueError("Policy configuration must be an object")

    expected = {
        "schema_version": "1.0",
        "policy_version": "1.0.0",
        "environment": "dev",
        "default_decision": "DENY",
        "enforcement_mode": "simulation",
        "rules": [],
    }

    if config != expected:
        raise ValueError(
            "Unsupported or unsafe policy configuration"
        )

    return config
