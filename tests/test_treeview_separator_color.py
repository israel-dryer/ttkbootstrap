"""Headless tests: Treeview column separators get a visible color.

Tk 9 draws a column's separator (`separator=True`) with the -background of the
style's Separator sublayout, falling back to the body's. Tk's own themes color
Treeview.Separator; without it the separators were drawn in the body color, so
they could not be seen.
"""
import pytest

import ttkbootstrap as ttk


def _lookup(app, style_name, option):
    return str(app.tk.call("ttk::style", "lookup", style_name, option))


@pytest.mark.parametrize("variant, style_name", [
    ("default", "Treeview"),
    ("table", "Table.Treeview"),
])
def test_separator_has_the_border_color(root, variant, style_name):
    root.style._get_builder().build_style(variant, "treeview")
    separator = _lookup(root, f"{style_name}.Separator", "-background")
    assert separator == _lookup(root, style_name, "-bordercolor")
    assert separator != _lookup(root, style_name, "-background")


def test_colored_treeview_separator_is_visible(root):
    ttk.Treeview(root, bootstyle="warning")  # builds warning.Treeview
    separator = _lookup(root, "warning.Treeview.Separator", "-background")
    assert separator != _lookup(root, "warning.Treeview", "-background")
