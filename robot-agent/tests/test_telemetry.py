import pytest
import telemetry

EXPECTED_BATTERY = 100


class FakeTuyaClient:
    def __init__(self, response):
        self.response = response

    def getstatus(self, device_id):
        return self.response


def test_collect_telemetry_saves_robot_data(monkeypatch):
    response = {
        "success": True,
        "result": [
            {"code": "electricity_left", "value": EXPECTED_BATTERY},
            {"code": "status", "value": "charge_done"},
            {"code": "mode", "value": "standby"},
        ],
    }

    client = FakeTuyaClient(response)
    saved_data = {}

    monkeypatch.setattr(
        telemetry, "save_telemetry", saved_data.update
    )

    result = telemetry.collect_telemetry(client, "test-device")

    assert result["electricity_left"] == EXPECTED_BATTERY
    assert result["status"] == "charge_done"
    assert saved_data == result


def test_collect_telemetry_raises_on_api_failure():
    client = FakeTuyaClient({"success": False, "result": []})

    with pytest.raises(RuntimeError):
        telemetry.collect_telemetry(client, "test-device")