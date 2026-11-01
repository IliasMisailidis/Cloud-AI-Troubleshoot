
"""Enterprise AIOps controlled execution service.

Security default: deny all execution requests.
"""

from dataclasses import dataclass

from aiops_agents.execution.audit import write_audit_event


@dataclass(frozen=True)
class ExecutionRequest:
    target: str
    action: str
    correlation_id: str
    requested_by: str


class ExecutionDeniedError(PermissionError):
    """Raised when an execution request is not authorized."""


def execute(request: ExecutionRequest) -> None:
    """Audit and deny execution until trusted authorization exists."""

    write_audit_event(
        correlation_id=request.correlation_id,
        target=request.target,
        action=request.action,
        decision="DENIED",
        requested_by=request.requested_by,
    )

    raise ExecutionDeniedError(
        "Execution denied: trusted authentication, "
        "authorization and audit are not yet configured."
    )
