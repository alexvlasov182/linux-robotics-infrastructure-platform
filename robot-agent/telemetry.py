from database import save_telemetry


def collect_telemetry(client, device_id: str) -> dict:
    response = client.getstatus(device_id)

    if not response.get("success"):
        raise RuntimeError("Failed to retrieve robot telemetry from Tuya")

    telemetry = {
        item["code"]: item["value"]
        for item in response["result"]
    }

    save_telemetry(telemetry)

    return telemetry