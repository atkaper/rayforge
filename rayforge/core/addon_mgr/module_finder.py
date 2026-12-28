"""
Import support for addon modules in worker processes.

The main process loads addon entry points directly from their files and
registers them under a synthetic ``rayforge_addons`` package namespace.
Worker processes are spawned fresh, so they do not inherit that namespace.
Without it, unpickling a task that references a function or class from an
addon fails with ``ModuleNotFoundError: No module named 'rayforge_addons'``.

:class:`AddonModuleFinder` makes the synthetic namespace importable in
worker processes by mapping each addon's canonical name to its root
directory. Submodules then resolve through the normal import machinery.
"""

from __future__ import annotations

import importlib.abc
import importlib.machinery
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

import yaml

logger = logging.getLogger(__name__)

ROOT_NAMESPACE = "rayforge_addons"
METADATA_FILENAME = "rayforge-addon.yaml"


def discover_addon_roots(
    addon_dirs: Sequence[Path],
) -> dict[str, Path]:
    """
    Map canonical addon names to their root directories.

    Directories are scanned in order; the first addon providing a given
    canonical name wins, matching :class:`AddonManager` discovery.
    Directories whose metadata cannot be parsed or has no usable name
    are ignored.

    Args:
        addon_dirs: Directories to scan for addons.

    Returns:
        Mapping from addon metadata ``name`` to the resolved addon root.
    """
    roots: dict[str, Path] = {}
    for addon_dir in addon_dirs:
        if not addon_dir.is_dir():
            continue
        try:
            children = sorted(addon_dir.iterdir())
        except OSError as e:
            logger.debug("Could not scan addon directory %s: %s", addon_dir, e)
            continue
        for child in children:
            if not child.is_dir():
                continue
            manifest = child / METADATA_FILENAME
            if not manifest.is_file():
                continue
            try:
                with manifest.open("r", encoding="utf-8") as f:
                    data = yaml.safe_load(f) or {}
            except (OSError, yaml.YAMLError) as e:
                logger.debug("Skipping addon at %s: %s", child, e)
                continue
            if not isinstance(data, dict):
                continue
            name = str(data.get("name") or "").strip()
            if not name or name in roots:
                continue
            roots[name] = child.resolve()
    return roots


class AddonModuleFinder(importlib.abc.MetaPathFinder):
    """
    Resolve ``rayforge_addons.*`` imports from installed addon roots.

    ``rayforge_addons`` and ``rayforge_addons.<name>`` are exposed as
    namespace packages whose search paths point at the addon directory.
    Deeper modules and packages are found by the standard path finder
    from there, so relative imports inside addons work as in the main
    process.
    """

    def __init__(self, addon_dirs: Sequence[Path]):
        self._addon_dirs = tuple(addon_dirs)
        self._roots: dict[str, Path] | None = None

    def _get_root(self, addon_id: str) -> Path | None:
        if self._roots is None:
            self._roots = discover_addon_roots(self._addon_dirs)
        root = self._roots.get(addon_id)
        if root is not None:
            return root
        # An addon may have been installed after the cache was populated.
        self._roots = discover_addon_roots(self._addon_dirs)
        return self._roots.get(addon_id)

    def find_spec(self, fullname, path=None, target=None):
        if fullname == ROOT_NAMESPACE:
            spec = importlib.machinery.ModuleSpec(
                fullname, loader=None, is_package=True
            )
            spec.submodule_search_locations = []
            return spec

        prefix = f"{ROOT_NAMESPACE}."
        if not fullname.startswith(prefix):
            return None

        addon_id, sep, _rest = fullname[len(prefix) :].partition(".")
        if sep:
            return None

        root = self._get_root(addon_id)
        if root is None:
            return None

        spec = importlib.machinery.ModuleSpec(
            fullname, loader=None, is_package=True
        )
        spec.submodule_search_locations = [str(root)]
        return spec


_installed_finder: AddonModuleFinder | None = None


def install_addon_finder(
    addon_dirs: Sequence[Path],
) -> AddonModuleFinder:
    """
    Install the addon module finder at the front of ``sys.meta_path``.

    Idempotent: a second call updates the finder's addon directories
    without inserting another finder.
    """
    global _installed_finder
    if _installed_finder is not None:
        _installed_finder._addon_dirs = tuple(addon_dirs)
        _installed_finder._roots = None
        return _installed_finder

    finder = AddonModuleFinder(addon_dirs)
    sys.meta_path.insert(0, finder)
    _installed_finder = finder
    logger.debug("Installed AddonModuleFinder.")
    return finder


def reset_addon_finder() -> None:
    """Remove the installed addon finder, e.g. for test teardown."""
    global _installed_finder
    if _installed_finder is not None:
        if _installed_finder in sys.meta_path:
            sys.meta_path.remove(_installed_finder)
        _installed_finder = None
