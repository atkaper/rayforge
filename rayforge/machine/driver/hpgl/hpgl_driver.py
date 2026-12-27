"""HPGL file-export driver for plotters and drag cutters.

This driver encodes jobs as HPGL text and exports them through the
normal machine-code save action. It deliberately has no serial,
parallel or usblp transport: operators spool the exported file with
their own flow-controlled workflow, for example
``pv -L 1k job.hpgl | sudo tee /dev/usb/lp0``.
"""

from gettext import gettext as _
from typing import TYPE_CHECKING

from raygeo.ops import convert as raygeo_convert
from raygeo.ops.convert import Encoder

from ....core.varset import IntVar, VarSet
from ..driver import DriverMaturity
from ..dummy import NoDeviceDriver
from .encoder import (
    DEFAULT_TOOL0_FORCE,
    DEFAULT_TOOL0_SPEED,
    DEFAULT_TOOL1_FORCE,
    DEFAULT_TOOL1_SPEED,
    build_hpgl_spec,
)

if TYPE_CHECKING:
    from raygeo.ops import Ops

    from ....core.doc import Doc
    from ...models.machine import Machine

HPGL_SPEC_AVAILABLE = hasattr(raygeo_convert, "HpglSpec")


class HpglPlotterDriver(NoDeviceDriver):
    """Export HPGL jobs for external plotters and cutters."""

    label = _("HPGL plotter/cutter")
    subtitle = _("Export HPGL files for external plotters and cutters")
    maturity = DriverMaturity.EXPERIMENTAL
    uses_gcode = False
    supports_settings = False
    available = HPGL_SPEC_AVAILABLE

    @classmethod
    def get_setup_vars(cls) -> "VarSet":
        return VarSet(
            title=_("HPGL plotter/cutter"),
            description=_(
                "Force and speed values used in HPGL FS and VS commands."
            ),
            vars=[
                IntVar(
                    key="tool0_force",
                    label=_("Tool 0 Force"),
                    description=_("HPGL FS force value for tool 0"),
                    default=DEFAULT_TOOL0_FORCE,
                    min_val=0,
                ),
                IntVar(
                    key="tool0_speed",
                    label=_("Tool 0 Speed"),
                    description=_("HPGL VS speed value for tool 0"),
                    default=DEFAULT_TOOL0_SPEED,
                    min_val=0,
                ),
                IntVar(
                    key="tool1_force",
                    label=_("Tool 1 Force"),
                    description=_("HPGL FS force value for tool 1"),
                    default=DEFAULT_TOOL1_FORCE,
                    min_val=0,
                ),
                IntVar(
                    key="tool1_speed",
                    label=_("Tool 1 Speed"),
                    description=_("HPGL VS speed value for tool 1"),
                    default=DEFAULT_TOOL1_SPEED,
                    min_val=0,
                ),
            ],
        )

    @classmethod
    def create_native_encoder(
        cls,
        machine: "Machine",
        doc: "Doc",
        ops: "Ops",
    ) -> Encoder:
        return Encoder(build_hpgl_spec(machine, doc, ops))
