import logging
import signal
import threading

from config import load_config
from telemetry import collect_telemetry
from tuya_client import create_tuya_client

POLL_INTERVAL_SECONDS = 60

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("robot-agent")
shutdown_event = threading.Event()


def handle_shutdown(signum, frame):
    logger.info("Received shutdown signal: %s", signum)
    shutdown_event.set()


def main():
    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    logger.info("Starting Robot Agent")

    config = load_config()
    client = create_tuya_client(config)

    while not shutdown_event.is_set():
        try:
            telemetry = collect_telemetry(client, config.device_id)
            logger.info("Robot telemetry: %s", telemetry)
        except Exception:
            logger.exception("Failed to collect robot telemetry")

        shutdown_event.wait(POLL_INTERVAL_SECONDS)

    logger.info("Robot Agent stopped gracefully")


if __name__ == "__main__":
    main()