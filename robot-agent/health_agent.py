import platform
import shutil
import time

import psutil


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


if __name__ == "__main__":
    print("Starting Robot Health Agent...", flush=True)

    while True:
        health = collect_health()

        print("\n=== ROBOT NODE HEALTH ===", flush=True)

        for metric, value in health.items():
            print(f"{metric}: {value}", flush=True)

        time.sleep(10)