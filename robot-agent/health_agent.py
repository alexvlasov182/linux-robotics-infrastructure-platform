import logging
import platform
import shutil
import signal
import time

import psutil


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("robot-health-agent")

running = True


def handle_shutdown(signum, frame):
    global running
    logger.info("Received shutdown signal: %s", signum)
    running = False


def collect_health():
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage("/")

    return {
        "hostname": platform.node(),
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "memory_usage_percent": memory.percent,
        "memory_total_gb": round(memory.total / (1024 ** 3), 2),
        "memory_available_gb": round(memory.available / (1024 ** 3), 2),
        "disk_usage_percent": round(disk.used / disk.total * 100, 2),
        "disk_free_gb": round(disk.free / (1024 ** 3), 2),
    }


def main():
    global running

    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    logger.info("Starting Robot Health Agent")

    while running:
        try:
            health = collect_health()

            for metric, value in health.items():
                logger.info("%s: %s", metric, value)

        except Exception:
            logger.exception("Failed to collect system health metrics")

        if running:
            time.sleep(10)

    logger.info("Robot Health Agent stopped gracefully")


if __name__ == "__main__":
    main()
