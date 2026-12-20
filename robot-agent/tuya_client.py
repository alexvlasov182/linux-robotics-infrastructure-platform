import tinytuya
from config import TuyaConfig


def create_tuya_client(config: TuyaConfig):
    return tinytuya.Cloud(
        apiRegion=config.api_region,
        apiKey=config.access_id,
        apiSecret=config.access_secret,
    )
