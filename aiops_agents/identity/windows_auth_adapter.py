
"""Windows Integrated Authentication Adapter.

Initial implementation: fail-closed.
Trusted Kerberos authentication is not integrated yet.
"""

from dataclasses import dataclass

from aiops_agents.identity.identity_provider import (
    AuthenticationError,
    VerifiedIdentity,
)


@dataclass(frozen=True)
class WindowsAuthRequest:
    correlation_id: str


class WindowsAuthenticationAdapter:
    """Adapter for future Windows Integrated Authentication."""

    def authenticate(
        self,
        request: WindowsAuthRequest,
    ) -> VerifiedIdentity:
        """Reject requests until trusted authentication is configured."""

        raise AuthenticationError(
            "Windows authentication denied: "
            "trusted Kerberos verification unavailable"
        )
