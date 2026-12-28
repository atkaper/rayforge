"""HPGL encoder routing through the Rayforge driver seam."""

import asyncio
import json

import pytest
from raygeo.ops import Ops
from raygeo.ops import convert as raygeo_convert

from rayforge.core.doc import Doc
from rayforge.machine.driver import find_driver_cls
from rayforge.machine.driver.hpgl import HpglPlotterDriver
from rayforge.machine.driver.hpgl.encoder import (
    build_hpgl_context,
    build_hpgl_spec,
)
from rayforge.machine.models.laser import LaserHead

HpglSpec = getattr(raygeo_convert, "HpglSpec", None)

pytestmark = pytest.mark.skipif(
    HpglSpec is None,
    reason="requires a raygeo release with HpglSpec",
)


@pytest.fixture(autouse=True)
def _zero_debounce(zero_debounce_delay):
    """Apply zero debounce delay to all tests in this file."""


class TestHpglEncoderRouting:
    async def _setup_machine(self, machine, task_mgr):
        machine.auto_connect = False
        machine.add_head(LaserHead())
        machine.set_driver(HpglPlotterDriver, {})
        await asyncio.to_thread(task_mgr.wait_until_settled, 5000)
        await asyncio.sleep(0.1)
        await asyncio.to_thread(task_mgr.wait_until_settled, 5000)
        return machine

    @pytest.mark.asyncio
    async def test_context_from_machine(self, machine, task_mgr):
        spec_cls = HpglSpec
        assert spec_cls is not None
        await self._setup_machine(machine, task_mgr)

        context = build_hpgl_context(machine, Doc())

        assert context["units_per_mm"] == 40.0
        assert context["max_vs"] == 10
        assert context["speed_reference_mm_min"] == 1000.0
        assert context["default_head_uid"] == machine.get_default_head().uid
        assert context["heads"][0]["tool_number"] == 0
        assert context["tool_profiles"][0] == {
            "tool_number": 0,
            "pen": 1,
            "force": 250,
        }
        assert isinstance(build_hpgl_spec(machine, Doc(), Ops()), spec_cls)
        assert find_driver_cls("HpglPlotterDriver") is HpglPlotterDriver
        assert HpglPlotterDriver.uses_gcode is False

    def test_setup_vars_expose_force_and_speed_calibration(self):
        keys = set(HpglPlotterDriver.get_setup_vars().keys())
        assert {"tool0_force", "tool1_force", "max_vs"} <= keys
        assert "tool0_speed" not in keys
        assert "tool1_speed" not in keys
        assert HpglPlotterDriver.supports_travel_speed(None) is False

    @pytest.mark.asyncio
    async def test_force_override_and_speed_calibration(
        self, machine, task_mgr
    ):
        await self._setup_machine(machine, task_mgr)
        machine.set_max_cut_speed(2000)
        machine.driver_args.update(
            {
                "tool0_force": 300,
                "tool1_force": 400,
                "max_vs": 20,
            }
        )

        context = build_hpgl_context(machine, Doc())

        assert context["tool_profiles"] == [
            {"tool_number": 0, "pen": 1, "force": 300},
            {"tool_number": 1, "pen": 2, "force": 400},
        ]
        assert context["max_vs"] == 20
        assert context["speed_reference_mm_min"] == 2000.0

    @pytest.mark.asyncio
    async def test_driver_selects_hpgl_spec_and_encodes(
        self, machine, task_mgr
    ):
        spec_cls = HpglSpec
        assert spec_cls is not None
        await self._setup_machine(machine, task_mgr)

        encoder = HpglPlotterDriver.create_native_encoder(
            machine, Doc(), Ops()
        )
        assert isinstance(encoder.spec, spec_cls)
        context = json.loads(encoder.spec.context_json)
        assert context["default_head_uid"] == machine.get_default_head().uid

        ops = Ops()
        ops.set_feed_rate(500.0)
        ops.move_to(0.0, 0.0, 0.0)
        ops.line_to(10.0, 0.0, 0.0)
        out = ops.encode(encoder)

        assert out.text is not None
        assert "IN;" in out.text
        assert "SP1;" in out.text
        assert "VS5;" in out.text
        assert "PA400,0;" in out.text
        assert "PD;" in out.text
