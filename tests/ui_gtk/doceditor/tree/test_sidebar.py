# flake8: noqa: E402
"""UI tests for the document Sidebar container."""

import gi

gi.require_version("Gtk", "4.0")

from unittest.mock import MagicMock

import pytest
from gi.repository import Gtk

from rayforge.doceditor.tree.sidebar import Sidebar


@pytest.mark.ui
def test_measure_allows_shrinking_to_minimum_with_usable_natural_width():
    sidebar = Sidebar(MagicMock())

    minimum, natural, _, _ = sidebar.measure(Gtk.Orientation.HORIZONTAL, -1)

    assert minimum == Sidebar._MIN_WIDTH
    assert natural >= Sidebar._NATURAL_WIDTH


@pytest.mark.ui
def test_desired_width_restores_when_space_allows():
    sidebar = Sidebar(MagicMock())
    sidebar.set_visible(True)
    sidebar.set_desired_width(420)
    paned = MagicMock()
    paned.get_property.return_value = 800
    paned.get_position.return_value = 240

    sidebar._on_paned_max_position_changed(paned, None)

    paned.set_position.assert_called_once_with(420)


@pytest.mark.ui
def test_desired_width_is_clamped_to_max_position():
    sidebar = Sidebar(MagicMock())
    sidebar.set_visible(True)
    sidebar.set_desired_width(420)
    paned = MagicMock()
    paned.get_property.return_value = 300
    paned.get_position.return_value = 200

    sidebar._on_paned_max_position_changed(paned, None)

    paned.set_position.assert_called_once_with(300)
