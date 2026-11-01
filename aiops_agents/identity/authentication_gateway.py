
"""Authentication Gateway for Enterprise Agentic AIOps.

Authentication must succeed before policy evaluation.
No privileged execution is performed here.
"""

from dataclasses import dataclass

from aiops_agents.identity.identity_provider import (
    AuthenticationError,
    IdentityRequest,
    authenticate,
)
from aiops_agents.policy.policy_engine import (
    PolicyDecision,
    PolicyRequest,
    PolicyResult,
    evaluate_policy,
)
from aiops_agents.identity.authorization_context import (
    AuthorizationContext,
    AuthorizationContextError,
    validate_authorization_context,
)

@dataclass(frozen=True)
class GatewayRequest:
    username: str
    target: str
    action: str
    correlation_id: str


def authorize_request(request: GatewayRequest) -> PolicyResult:
    """Authenticate first; deny if authentication fails."""

    try:
        identity = authenticate(
            IdentityRequest(
                username=request.username,
                correlation_id=request.correlation_id,
            )
        )
    except Exception:
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Authentication failed or unavailable",
            correlation_id=request.correlation_id,
        )

    if identity.correlation_id != request.correlation_id:
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Identity correlation mismatch",
            correlation_id=request.correlation_id,
        )

    try:
        context = AuthorizationContext(
            subject_id=identity.subject_id,
            identity_provider=identity.identity_provider,
            roles=identity.roles,
            correlation_id=identity.correlation_id,
        )
        validate_authorization_context(context)
    except (AuthorizationContextError, TypeError, ValueError):
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Trusted authorization context unavailable",
            correlation_id=request.correlation_id,
        )
    return evaluate_policy(
        PolicyRequest(
            target=request.target,
            action=request.action,
            requested_by=identity.subject_id,
            correlation_id=request.correlation_id,
        )
    )

def authorize_windows_request(
    request: GatewayRequest,
) -> PolicyResult:
    """Windows authentication entry point. Fail closed."""

    from aiops_agents.identity.windows_auth_adapter import (
        WindowsAuthRequest,
        WindowsAuthenticationAdapter,
    )

    adapter = WindowsAuthenticationAdapter()

    try:
        adapter.authenticate(
            WindowsAuthRequest(
                correlation_id=request.correlation_id,
            )
        )
    except Exception:
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Windows authentication failed or unavailable",
            correlation_id=request.correlation_id,
        )

    # Authentication success is not sufficient for authorization.
    # Trusted context issuance is not implemented yet.
    return PolicyResult(
        decision=PolicyDecision.DENY,
        reason="Trusted Windows authorization context unavailable",
        correlation_id=request.correlation_id,
    )
