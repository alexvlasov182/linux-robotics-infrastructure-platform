import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class TuyaConfig:
    api_region: str
    access_id: str
    access_secret: str
    device_id: str


def load_config() -> TuyaConfig:
    required = {
        "TUYA_API_REGION": os.getenv("TUYA_API_REGION"),
        "TUYA_ACCESS_ID": os.getenv("TUYA_ACCESS_ID"),
        "TUYA_ACCESS_SECRET": os.getenv("TUYA_ACCESS_SECRET"),
        "TUYA_DEVICE_ID": os.getenv("TUYA_DEVICE_ID"),
    }

    missing = [key for key, value in required.items() if not value]

    if missing:
        raise RuntimeError(
            f"Missing required environment variables: {', '.join(missing)}"
        )

    return TuyaConfig(
        api_region=required["TUYA_API_REGION"],
        access_id=required["TUYA_ACCESS_ID"],
        access_secret=required["TUYA_ACCESS_SECRET"],
        device_id=required["TUYA_DEVICE_ID"],
    )
