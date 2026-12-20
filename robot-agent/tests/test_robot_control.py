import pytest
from robot_control import control_robot, send_command

EXPECTED_START_COMMANDS = 2


class FakeTuyaClient:
    def __init__(self, response=None):
        self.commands = []
        self.response = response or {"success": True, "result": True}

    def sendcommand(self, device_id, command):
        self.commands.append((device_id, command))
        return self.response


def test_start_robot_sends_expected_commands(monkeypatch):
    client = FakeTuyaClient()
    monkeypatch.setattr("robot_control.time.sleep", lambda _: None)

    result = control_robot(
        "start",
        client,
        "test-device",
        confirm=lambda _: "START",
    )

    assert result is True
    assert len(client.commands) == EXPECTED_START_COMMANDS


def test_cancel_start_sends_no_commands():
    client = FakeTuyaClient()

    result = control_robot(
        "start",
        client,
        "test-device",
        confirm=lambda _: "NO",
    )

    assert result is False
    assert client.commands == []


def test_send_command_raises_on_api_failure():
    client = FakeTuyaClient({"success": False, "result": False})

    with pytest.raises(RuntimeError):
        send_command(client, "test-device", "mode", "smart")
