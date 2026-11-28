"""Headless tests: the Treeview and Tableview styles leave -padding unset.

On Tk 9 the Treeview style's -padding is not only the widget's own padding: Tk
also copies it into every row as the default padding of its items and cells.
`padding=0` there dropped Tk's default cell padding, so cell text ran into the
next column, and made Treeview.Cell -padding ineffective. The padding element
of the widget's layout already defaults to 0, so leaving it unset changes
nothing else, on Tk 8.6 too.
"""
import pytest

import ttkbootstrap as ttk


def _padding(app, style_name):
    return app.tk.call("ttk::style", "lookup", style_name, "-padding")


@pytest.mark.parametrize("variant, style_name", [
    ("default", "Treeview"),
    ("table", "Table.Treeview"),
])
def test_treeview_styles_leave_padding_unset(root, variant, style_name):
    root.style._get_builder().build_style(variant, "treeview")
    assert _padding(root, style_name) == ""


def test_colored_treeview_leaves_padding_unset(root):
    ttk.Treeview(root, bootstyle="success")  # builds success.Treeview
    assert _padding(root, "success.Treeview") == ""
