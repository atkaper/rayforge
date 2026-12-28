"""Tests for running addon task functions in worker processes."""

import asyncio
import shutil
import sys
from pathlib import Path
from unittest.mock import MagicMock, Mock, patch

import pytest
import yaml

from rayforge import config
from rayforge.core.addon_mgr.addon_manager import AddonManager, UpdateStatus
from rayforge.core.addon_mgr.module_finder import (
    AddonModuleFinder,
    discover_addon_roots,
)
from rayforge.core.hooks import PLUGIN_API_VERSION

ADDON_NAME = "worker_addon_test"
ADDON_DIR_NAME = "rayforge-addon-worker-test"


def _write_addon(addons_dir: Path) -> Path:
    addon_dir = addons_dir / ADDON_DIR_NAME
    pkg_dir = addon_dir / "plugin"
    pkg_dir.mkdir(parents=True)

    manifest = {
        "name": ADDON_NAME,
        "version": "1.0.0",
        "description": "Addon used to verify worker unpickling",
        "api_version": PLUGIN_API_VERSION,
        "author": {"name": "Test Author", "email": "test@example.org"},
        "provides": {"worker": "plugin.worker"},
    }
    (addon_dir / "rayforge-addon.yaml").write_text(
        yaml.safe_dump(manifest), encoding="utf-8"
    )
    (pkg_dir / "__init__.py").write_text("", encoding="utf-8")
    (pkg_dir / "models.py").write_text(
        "from dataclasses import dataclass\n"
        "\n"
        "@dataclass\n"
        "class Result:\n"
        "    value: int\n",
        encoding="utf-8",
    )
    (pkg_dir / "worker.py").write_text(
        "from .models import Result\n"
        "\n"
        "def double(context, value):\n"
        "    return Result(value=value * 2)\n",
        encoding="utf-8",
    )
    return addon_dir


def _cleanup_addon(module_prefix: str, addon_dir: Path) -> None:
    for name in list(sys.modules):
        if name == module_prefix or name.startswith(module_prefix + "."):
            del sys.modules[name]
    shutil.rmtree(addon_dir, ignore_errors=True)


def test_discover_addon_roots_uses_canonical_name(tmp_path):
    addons_dir = tmp_path / "addons"
    addon_dir = _write_addon(addons_dir)

    roots = discover_addon_roots([addons_dir])

    assert roots == {ADDON_NAME: addon_dir.resolve()}


def test_finder_resolves_addon_namespace(tmp_path):
    addons_dir = tmp_path / "addons"
    addon_dir = _write_addon(addons_dir)
    finder = AddonModuleFinder([addons_dir])

    root_spec = finder.find_spec("rayforge_addons")
    assert root_spec is not None
    assert root_spec.submodule_search_locations == []

    addon_spec = finder.find_spec(f"rayforge_addons.{ADDON_NAME}")
    assert addon_spec is not None
    assert addon_spec.submodule_search_locations == [str(addon_dir.resolve())]

    assert finder.find_spec("unrelated.module") is None
    assert finder.find_spec(f"rayforge_addons.{ADDON_NAME}.plugin") is None


@pytest.mark.asyncio
async def test_addon_function_unpickles_in_worker(task_mgr):
    """
    A task function from an addon module must be importable in the spawned
    worker process when the queued job is unpickled.
    """
    addons_dir = config.ADDONS_DIR
    module_prefix = f"rayforge_addons.{ADDON_NAME}"
    addon_dir = _write_addon(addons_dir)

    try:
        manager = AddonManager([addons_dir], addons_dir, Mock(), MagicMock())
        with patch.object(
            manager,
            "_check_version_compatibility",
            return_value=UpdateStatus.UP_TO_DATE,
        ):
            manager.load_addon(addon_dir, version="1.0.0")

        assert ADDON_NAME in manager.loaded_addons
        module = sys.modules[f"{module_prefix}.plugin.worker"]
        assert sys.modules[f"{module_prefix}.plugin.models"]

        done = asyncio.Event()
        completed_tasks = []

        def on_done(task):
            completed_tasks.append(task)
            done.set()

        task_mgr.run_process(
            module.double,
            21,
            key="addon-worker-test",
            when_done=on_done,
        )

        await asyncio.wait_for(done.wait(), timeout=30)
        result = completed_tasks[0].result()
        assert result.value == 42
    finally:
        _cleanup_addon(module_prefix, addon_dir)
