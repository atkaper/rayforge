"""Inputs for the HPGL plotter/cutter encoder.

The encoder itself lives in raygeo (``raygeo.ops.convert.HpglSpec``).
This module converts the Rayforge machine and head models into the
plain, JSON-serialisable job context the encoder accepts, so no domain
model crosses the Python/Rust boundary. It belongs to the driver
package: the pipeline only asks the driver for an encoder spec.
"""

import json
from gettext import gettext as _
from typing import TYPE_CHECKING, Any

from raygeo.ops import convert as raygeo_convert

if TYPE_CHECKING:
    from ....core.doc import Doc
    from ...models.machine import Machine

DEFAULT_UNITS_PER_MM = 40.0
DEFAULT_ORIGIN_MM = 0.0
DEFAULT_MAX_VS = 10
DEFAULT_SPEED_REFERENCE_MM_MIN = 1000.0
DEFAULT_TOOL0_FORCE = 250
DEFAULT_TOOL1_FORCE = 350

#: Default Vevor-style pen/force profiles. These match the converter
#: contributed for rayforge-org/rayforge#1038.
DEFAULT_TOOL_PROFILES = [
    {
        "tool_number": 0,
        "pen": 1,
        "force": DEFAULT_TOOL0_FORCE,
    },
    {
        "tool_number": 1,
        "pen": 2,
        "force": DEFAULT_TOOL1_FORCE,
    },
]


def _int_setting(driver_args: dict, key: str, default: int) -> int:
    value = driver_args.get(key)
    if value in (None, ""):
        return default
    return int(value)


def _build_tool_profiles(driver_args: dict) -> list[dict]:
    profiles = []
    for default in DEFAULT_TOOL_PROFILES:
        tool = default["tool_number"]
        profiles.append(
            {
                "tool_number": tool,
                "pen": default["pen"],
                "force": _int_setting(
                    driver_args, f"tool{tool}_force", default["force"]
                ),
            }
        )
    return profiles


def build_hpgl_context(machine: "Machine", doc: "Doc", ops=None) -> dict:
    """Build the job context dict for ``raygeo.ops.convert.HpglSpec``."""
    driver_args = machine.driver_args
    default_head = machine.get_default_head()
    max_cut_speed = float(machine.max_cut_speed)
    if max_cut_speed <= 0.0:
        max_cut_speed = DEFAULT_SPEED_REFERENCE_MM_MIN

    return {
        "units_per_mm": float(
            driver_args.get("units_per_mm") or DEFAULT_UNITS_PER_MM
        ),
        "origin_x_mm": float(
            driver_args.get("origin_x_mm") or DEFAULT_ORIGIN_MM
        ),
        "origin_y_mm": float(
            driver_args.get("origin_y_mm") or DEFAULT_ORIGIN_MM
        ),
        "max_vs": _int_setting(driver_args, "max_vs", DEFAULT_MAX_VS),
        "speed_reference_mm_min": max_cut_speed,
        "default_head_uid": default_head.uid if default_head else "",
        "heads": [
            {"uid": head.uid, "tool_number": head.tool_number}
            for head in machine.heads
        ],
        "tool_profiles": _build_tool_profiles(driver_args),
    }


def build_hpgl_spec(machine: "Machine", doc: "Doc", ops=None) -> Any:
    """Build the HPGL encoder spec for a job on *machine*."""
    spec_cls = getattr(raygeo_convert, "HpglSpec", None)
    if spec_cls is None:
        raise RuntimeError(_("HPGL export requires a newer raygeo release"))
    return spec_cls(json.dumps(build_hpgl_context(machine, doc, ops)))
