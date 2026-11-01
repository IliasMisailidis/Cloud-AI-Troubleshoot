
"""Enterprise Agentic AIOps Identity Provider.

Initial implementation: fail-closed, no authentication enabled.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class IdentityRequest:
    username: str
    correlation_id: str


@dataclass(frozen=True)
class VerifiedIdentity:
    subject_id: str
    identity_provider: str
    roles: tuple[str, ...]
    correlation_id: str


class AuthenticationError(PermissionError):
    """Raised when identity verification fails."""


def authenticate(request: IdentityRequest) -> VerifiedIdentity:
    """Reject authentication until a trusted provider is configured."""

    raise AuthenticationError(
        "Authentication denied: no trusted identity provider configured"
    )
