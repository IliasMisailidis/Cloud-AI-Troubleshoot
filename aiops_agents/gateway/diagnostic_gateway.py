
"""Read-only diagnostic gateway for Windows infrastructure."""

from dataclasses import dataclass
from pathlib import Path


ALLOWED_ACTIONS = frozenset({
    "Get-NetworkAdapters",
})


@dataclass(frozen=True)
class DiagnosticRequest:
    target: str
    action: str
    correlation_id: str


def validate_request(request: DiagnosticRequest) -> None:
    """Validate a diagnostic request before execution."""

    if request.action not in ALLOWED_ACTIONS:
        raise ValueError(
            f"Diagnostic action is not allowed: {request.action}"
        )

    if request.target != "AIOPS-WIN11-01":
        raise ValueError(
            f"Diagnostic target is not allowed: {request.target}"
        )


def get_runner_path() -> Path:
    """Return the path of the trusted PowerShell runner."""

    runner_path = (
        Path(__file__).resolve().parents[1]
        / "runners"
        / "windows_diagnostics.ps1"
    )

    if not runner_path.is_file():
        raise FileNotFoundError(
            f"Windows diagnostic runner not found: {runner_path}"
        )

    return runner_path
