"""UI tests: snapshots of a real GTK widget."""

import time

import pytest
from gi.repository import Gdk, GLib, Graphene, Gtk
from mcp_server.preview import snapshot_widget_png

pytestmark = pytest.mark.ui

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


class _FilledWidget(Gtk.DrawingArea):
    def __init__(self):
        super().__init__(hexpand=True, vexpand=True)
        self.snapshot_count = 0

    def do_snapshot(self, snapshot):
        self.snapshot_count += 1
        color = Gdk.RGBA()
        color.parse("red")
        bounds = Graphene.Rect().init(
            0, 0, self.get_width(), self.get_height()
        )
        ctx = snapshot.append_cairo(bounds)
        ctx.set_source_rgba(color.red, color.green, color.blue, color.alpha)
        ctx.paint()


def _pump_until(predicate, timeout=5.0):
    context = GLib.MainContext.default()
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        while context.pending():
            context.iteration(False)
        if predicate():
            return
        time.sleep(0.01)
    pytest.fail("The GTK state did not settle")


def _make_window():
    widget = _FilledWidget()
    window = Gtk.Window(default_width=200, default_height=150)
    window.set_child(widget)
    window.present()
    _pump_until(lambda: widget.get_mapped() and widget.get_width() > 0)
    return window, widget


def test_snapshot_renders_while_a_redraw_is_pending():
    window, widget = _make_window()
    try:
        before = widget.snapshot_count
        widget.queue_draw()
        png = snapshot_widget_png(widget)
        assert widget.snapshot_count == before + 1
    finally:
        window.destroy()
    assert png.startswith(PNG_SIGNATURE)


def test_snapshot_renders_when_the_window_is_hidden():
    window, widget = _make_window()
    try:
        window.set_visible(False)
        _pump_until(lambda: not widget.get_mapped())
        before = widget.snapshot_count
        png = snapshot_widget_png(widget)
        assert widget.snapshot_count == before + 1
    finally:
        window.destroy()
    assert png.startswith(PNG_SIGNATURE)


def test_snapshot_rejects_a_widget_without_size():
    widget = _FilledWidget()
    with pytest.raises(RuntimeError, match="no size"):
        snapshot_widget_png(widget)
