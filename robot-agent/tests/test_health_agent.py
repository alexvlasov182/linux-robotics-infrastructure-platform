import importlib.util
from pathlib import Path
from unittest.mock import patch

import pytest

PERCENTAGE_MAX = 100

MODULE_PATH = Path(__file__).resolve().parents[1] / "health_agent.py"

spec = importlib.util.spec_from_file_location("health_agent", MODULE_PATH)

if spec is None or spec.loader is None:
    raise ImportError(f"Cannot load module from {MODULE_PATH}")

health_agent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(health_agent)


def test_collect_health_returns_expected_metrics():
    health = health_agent.collect_health()

    expected_keys = {
        "hostname",
        "cpu_usage_percent",
        "memory_usage_percent",
        "memory_total_gb",
        "memory_available_gb",
        "disk_usage_percent",
        "disk_free_gb",
    }

    assert set(health.keys()) == expected_keys
    assert isinstance(health["hostname"], str)
    assert 0 <= health["cpu_usage_percent"] <= PERCENTAGE_MAX
    assert 0 <= health["memory_usage_percent"] <= PERCENTAGE_MAX
    assert health["memory_total_gb"] > 0
    assert health["disk_free_gb"] >= 0


def test_collect_health_fails_when_memory_unavailable():
    with patch(
        "health_agent.psutil.virtual_memory",
        side_effect=RuntimeError("Memory information unavailable"),
    ), pytest.raises(
        RuntimeError,
        match="Memory information unavailable",
    ):
        health_agent.collect_health()
