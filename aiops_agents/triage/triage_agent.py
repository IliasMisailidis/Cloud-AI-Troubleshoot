import asyncio
import os
import json

from aiops_agents.tools.azure_monitor import get_recent_diagnostics
from azure.identity.aio import AzureCliCredential
from azure.identity import get_bearer_token_provider
from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient

MODEL = os.getenv("AIOPS_MODEL_DEPLOYMENT", "gpt-4.1-mini")
ENDPOINT = os.environ["AIOPS_FOUNDRY_ENDPOINT"]

credential = AzureCliCredential()

async def token_provider():
    token = await credential.get_token(
        "https://ai.azure.com/.default"
    )
    return token.token

client = OpenAIChatClient(
    model=MODEL,
    base_url=ENDPOINT,
    api_key=token_provider,
)

agent = Agent(
    client=client,
    name="AIOps-Triage-Agent",
    description="Enterprise infrastructure incident triage agent",
    instructions="""
You are an Enterprise AIOps L2/L3 Incident Triage Agent.

Your responsibilities:
1. Analyze infrastructure incidents.
2. Assess severity and business impact.
3. Identify likely affected components.
4. Recommend the first three read-only diagnostic checks.
5. Recommend escalation to the Diagnosis Agent when appropriate.

Security rules:
- Never execute remediation.
- Never claim diagnostics were executed unless tool results prove it.
- Never invent monitoring results.
- Clearly distinguish observations from hypotheses.
- Require human approval before any infrastructure change.

Return:
- Incident Summary
- Severity
- Affected Components
- Initial Diagnostic Checks
- Recommended Next Action
""",
)


async def main():
    events = get_recent_diagnostics(limit=5)

    incident = (
        "Analyze the following real Azure Monitor diagnostic events. "
        "Do not assume they represent an active incident. "
        "If all events are successful connectivity tests, report that "
        "no infrastructure failure is confirmed.\n\n"
        + json.dumps(events, indent=2, default=str)
    )

    response = await agent.run(incident)
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
