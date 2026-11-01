
"""Structured audit logging for Enterprise Agentic AIOps."""

import json
from datetime import datetime, timezone
from pathlib import Path

AUDIT_FILE = (
    Path(__file__).resolve().parents[2]
    / "logs"
    / "execution_audit.jsonl"
)

ALLOWED_DECISIONS = frozenset({
    "DENIED",
    "APPROVED",
    "FAILED",
    "COMPLETED",
})


def write_audit_event(
    correlation_id: str,
    target: str,
    action: str,
    decision: str,
    requested_by: str,
) -> None:
    """Write a structured audit event without credentials."""

    if decision not in ALLOWED_DECISIONS:
        raise ValueError("Invalid audit decision")

    event = {
        "TimestampUtc": datetime.now(timezone.utc).isoformat(),
        "CorrelationId": correlation_id,
        "Target": target,
        "Action": action,
        "Decision": decision,
        "RequestedBy": requested_by,
    }

    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False) + "\n")
