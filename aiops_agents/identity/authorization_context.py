
"""Authorization Context for Enterprise Agentic AIOps.

Initial implementation: fail-closed.
No trusted identity provider is configured yet.
"""

from dataclasses import dataclass


class AuthorizationContextError(PermissionError):
    """Raised when a trusted authorization context is unavailable."""


@dataclass(frozen=True)
class AuthorizationContext:
    subject_id: str
    identity_provider: str
    roles: tuple[str, ...]
    correlation_id: str


def create_authorization_context() -> AuthorizationContext:
    """Deny context creation until trusted authentication is integrated."""

    raise AuthorizationContextError(
        "Authorization context denied: trusted authentication unavailable"
    )


def validate_authorization_context(
    context: AuthorizationContext,
) -> None:
    """Reject contexts until trusted identity validation is available."""

    raise AuthorizationContextError(
        "Authorization denied: trusted context validation unavailable"
    )
