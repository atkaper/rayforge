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

from ..driver import DriverMaturity
from ..dummy import NoDeviceDriver
from .encoder import build_hpgl_spec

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
    def create_native_encoder(
        cls,
        machine: "Machine",
        doc: "Doc",
        ops: "Ops",
    ) -> Encoder:
        return Encoder(build_hpgl_spec(machine, doc, ops))
