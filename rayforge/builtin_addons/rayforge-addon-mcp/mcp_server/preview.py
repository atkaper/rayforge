"""Render a canvas widget to PNG bytes."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Gsk", "4.0")
gi.require_version("Graphene", "1.0")

from gi.repository import Graphene, Gsk, Gtk  # noqa: E402


def snapshot_widget_png(widget: Gtk.Widget) -> bytes:
    """Render a widget to PNG bytes. Call on the main thread."""
    width = widget.get_width()
    height = widget.get_height()
    if width <= 0 or height <= 0:
        raise RuntimeError("The canvas has no size")
    snapshot = Gtk.Snapshot.new()
    widget.do_snapshot(snapshot)
    node = snapshot.to_node()
    if node is None:
        raise RuntimeError("The canvas rendered nothing")
    renderer = Gsk.CairoRenderer.new()
    renderer.realize(None)
    try:
        bounds = Graphene.Rect().init(0, 0, width, height)
        texture = renderer.render_texture(node, bounds)
        if texture is None:
            raise RuntimeError("The canvas could not be rendered")
        return texture.save_to_png_bytes().get_data()
    finally:
        renderer.unrealize()
