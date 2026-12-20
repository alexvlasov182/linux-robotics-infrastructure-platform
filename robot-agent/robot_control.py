import argparse
import time
from collections.abc import Callable

from config import load_config
from tuya_client import create_tuya_client


def send_command(client, device_id: str, code: str, value: object) -> None:
    command = {"commands": [{"code": code, "value": value}]}
    result = client.sendcommand(device_id, command)

    if not result.get("success") or result.get("result") is False:
        raise RuntimeError(f"Tuya command failed: {code}")


def control_robot(
    action: str,
    client,
    device_id: str,
    confirm: Callable[[str], str] = input,
) -> bool:
    if action == "start":
        if confirm("Type START to confirm: ") != "START":
            return False

        send_command(client, device_id, "mode", "smart")
        time.sleep(2)
        send_command(client, device_id, "power_go", True)

    elif action == "dock":
        if confirm("Type DOCK to confirm: ") != "DOCK":
            return False

        send_command(client, device_id, "mode", "chargego")

    else:
        raise ValueError(f"Unsupported action: {action}")

    return True


def main() -> None:

    parser = argparse.ArgumentParser(description="Control the Tuya robot")
    parser.add_argument("action", choices=["start", "dock"])
    args = parser.parse_args()

    config = load_config()
    client = create_tuya_client(config)

    print("WARNING: This command may physically move the robot.")
    completed = control_robot(args.action, client, config.device_id)

    if completed:
        print(client.getstatus(config.device_id))
    else:
        print("Operation cancelled.")


if __name__ == "__main__":
    main()
