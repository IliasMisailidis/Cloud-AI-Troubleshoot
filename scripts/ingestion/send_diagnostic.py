
import json
import shutil
import os
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


AZ_CLI = shutil.which("az.cmd") or shutil.which("az")


def get_access_token():
    """Acquire an Azure Monitor token using the Azure CLI login."""
    if not os.path.isfile(AZ_CLI):
        raise RuntimeError(f"Azure CLI was not found: {AZ_CLI}")

    try:
        result = subprocess.run(
            [
                AZ_CLI,
                "account",
                "get-access-token",
                "--resource",
                "https://monitor.azure.com/",
                "--query",
                "accessToken",
                "--output",
                "tsv",
            ],
            capture_output=True,
            text=True,
            check=True,
            shell=True,
        )

        token = result.stdout.strip()
        if not token:
            raise RuntimeError("Azure CLI returned an empty access token.")

        return token

    except subprocess.CalledProcessError as exc:
        details = (exc.stderr or exc.stdout or str(exc)).strip()
        raise RuntimeError(
            f"Azure CLI token acquisition failed: {details}"
        ) from exc


def main():
    endpoint = os.environ.get(
        "AIOPS_DCE_ENDPOINT", ""
    ).rstrip("/")
    dcr_id = os.environ.get(
        "AIOPS_DCR_IMMUTABLE_ID", ""
    )
    stream = os.environ.get(
        "AIOPS_DCR_STREAM",
        "Custom-AIOpsDiagnostics",
    )

    if not endpoint or not dcr_id:
        print(
            "ERROR: Set AIOPS_DCE_ENDPOINT and "
            "AIOPS_DCR_IMMUTABLE_ID in this PowerShell session."
        )
        return 2

    url = (
        f"{endpoint}/dataCollectionRules/{dcr_id}"
        f"/streams/{stream}?api-version=2023-01-01"
    )

    event = [
        {
            "TimeGenerated": datetime.now(timezone.utc).isoformat(),
            "Computer": os.environ.get("COMPUTERNAME", "AIOPS-TEST"),
            "Severity": "Information",
            "Component": "Azure-Ingestion",
            "DiagnosticAction": "Python-Connectivity-Test",
            "Result": "PASS",
            "CorrelationId": str(uuid.uuid4()),
        }
    ]

    try:
        token = get_access_token()
        body = json.dumps(event).encode("utf-8")

        request = Request(
            url=url,
            data=body,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json; charset=utf-8",
            },
            method="POST",
        )

        with urlopen(request, timeout=30) as response:
            print(f"HTTP Status: {response.status}")
            print(f"CorrelationId: {event[0]['CorrelationId']}")
            return 0 if response.status == 204 else 1

    except HTTPError as exc:
        print(f"HTTP Error: {exc.code} {exc.reason}")
        details = exc.read().decode("utf-8", errors="replace")
        if details:
            print(details)
        return 1

    except (URLError, RuntimeError, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
