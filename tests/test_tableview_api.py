"""Headless tests for the 2.0 Tableview API normalization (PR C).

Covers the parts checkable without a real display:
- the top-level / widgets-package re-exports (``ttk.Tableview`` et al.),
- the two latent-bug regressions (``delete_column(cid=...)`` and the
  right-click-menu ``master`` self-assignment),
- ``insert_row`` raising instead of printing on empty values,
- the dead code (``reset_row_sort`` / the two private builders) being gone.
"""
import pytest

import ttkbootstrap as ttk
from ttkbootstrap import widgets as _widgets
from ttkbootstrap.widgets.tableview import (
    TableColumn,
    TableHeaderRightClickMenu,
    TableRow,
    Tableview,
)


# --------------------------------------------------------------------------
# re-exports
# --------------------------------------------------------------------------

def test_tableview_reexported_at_top_level():
    assert ttk.Tableview is Tableview
    assert ttk.TableColumn is TableColumn
    assert ttk.TableRow is TableRow
    for name in ("Tableview", "TableColumn", "TableRow"):
        assert name in ttk.__all__


def test_tableview_reexported_from_widgets_package():
    assert _widgets.Tableview is Tableview
    assert _widgets.TableColumn is TableColumn
    assert _widgets.TableRow is TableRow
    for name in ("Tableview", "TableColumn", "TableRow"):
        assert name in _widgets.__all__


# --------------------------------------------------------------------------
# latent-bug regressions
# --------------------------------------------------------------------------

def _make_table(root):
    return Tableview(
        root,
        coldata=["A", "B", "C"],
        rowdata=[["a1", "b1", "c1"], ["a2", "b2", "c2"]],
    )


def test_delete_column_by_cid(root):
    # Regression: delete_column used ``self.cidmap(int(cid))`` (calling a
    # dict), which raised TypeError before it could ever delete a column.
    tv = _make_table(root)
    assert len(tv.tablecolumns) == 3
    tv.delete_column(cid=1)
    assert len(tv.tablecolumns) == 2


def _first_cells(rows):
    return [row.values[0] for row in rows]


def _abcd(root, **kwargs):
    return Tableview(root, coldata=["n"], rowdata=[["a"], ["b"], ["c"], ["d"]], **kwargs)


@pytest.mark.parametrize("paginated", [False, True])
def test_delete_row_shown_by_a_search(root, paginated):
    tv = _abcd(root, paginated=paginated)
    tv.search_table_data("b", "n")
    tv.delete_row(iid=tv.tablerows_visible[0].iid)
    assert _first_cells(tv.tablerows_filtered) == []
    assert _first_cells(tv.tablerows_visible) == []
    tv.reset_table()
    assert _first_cells(tv.tablerows_visible) == ["a", "c", "d"]


def test_delete_row_hidden_by_a_search(root):
    tv = _abcd(root)
    iid = tv.tablerows[1].iid
    tv.search_table_data("a", "n")
    tv.delete_row(iid=iid)
    assert _first_cells(tv.tablerows) == ["a", "c", "d"]
    assert _first_cells(tv.tablerows_visible) == ["a"]


@pytest.mark.parametrize("shown_before", [False, True])
def test_delete_row_on_another_page(root, shown_before):
    tv = _abcd(root, paginated=True, pagesize=2)
    if shown_before:
        tv.goto_next_page()
        tv.goto_first_page()
    tv.get_row(index=3).delete()
    assert _first_cells(tv.tablerows) == ["a", "b", "c"]
    assert _first_cells(tv.tablerows_visible) == ["a", "b"]


def test_delete_only_row_of_the_last_page(root):
    tv = _abcd(root, paginated=True, pagesize=3)
    tv.goto_last_page()
    tv.delete_row(index=0)
    assert _first_cells(tv.tablerows_visible) == ["a", "b", "c"]


def test_delete_hidden_column(root):
    tv = _make_table(root)
    tv.hide_selected_column(cid=1)
    tv.delete_column(cid=1)
    cells = tv.view.set(tv.tablerows[0].iid)
    shown = {tv.view.heading(c, "text"): cells[c] for c in tv.view.cget("displaycolumns")}
    assert shown == {"A": "a1", "C": "c1"}


def test_header_rightclick_menu_master_is_the_table(root):
    # Regression: ``self.master = self.master`` never set master from the arg.
    tv = _make_table(root)
    menu = TableHeaderRightClickMenu(tv)
    assert menu.master is tv


# --------------------------------------------------------------------------
# insert_row empty-values behavior
# --------------------------------------------------------------------------

def test_insert_row_empty_values_raises(root):
    # Was a stdout ``print`` + silent ``None`` return; now a loud error.
    tv = _make_table(root)
    with pytest.raises(ValueError):
        tv.insert_row(values=[])


# --------------------------------------------------------------------------
# deletion by index
# --------------------------------------------------------------------------

@pytest.mark.parametrize("visible", [True, False])
@pytest.mark.parametrize("paginated", [False, True])
def test_delete_rows_by_indices(root, visible, paginated):
    tv = Tableview(root, coldata=["n"], rowdata=[["a"], ["b"], ["c"], ["d"]],
                   paginated=paginated, pagesize=2)
    tv.delete_rows(indices=[0, 1], visible=visible)
    assert [row.values[0] for row in tv.tablerows] == ["c", "d"]


@pytest.mark.parametrize("visible", [True, False])
def test_delete_columns_by_indices(root, visible):
    tv = Tableview(root, coldata=list("abcd"), rowdata=[[1, 2, 3, 4]])
    tv.delete_columns(indices=[0, 1], visible=visible)
    assert [c.headertext for c in tv.tablecolumns] == ["c", "d"]
    assert tv.tablerows[0].values == [3, 4]


def test_delete_by_original_index(root):
    tv = Tableview(root, coldata=["n", "v"], rowdata=[["a", 1], ["b", 2], ["c", 3]])
    tv.sort_column_data(cid=0, sort=1)  # shown as c, b, a
    tv.delete_row(index=0, visible=False)
    assert [row.values[0] for row in tv.tablerows] == ["c", "b"]
    tv.move_column_to_last(cid=0)  # shown as v, n
    tv.delete_column(index=0, visible=False)
    assert [c.headertext for c in tv.tablecolumns] == ["v"]


def test_delete_by_original_index_out_of_view(root):
    tv = Tableview(root, coldata=["n", "v"], rowdata=[["a", 1], ["b", 2]])
    tv.search_table_data("a", "n")
    tv.delete_row(index=1, visible=False)
    tv.hide_selected_column(cid=1)
    tv.delete_column(index=1, visible=False)
    assert [row.values for row in tv.tablerows] == [["a"]]
    assert [c.headertext for c in tv.tablecolumns] == ["n"]


# --------------------------------------------------------------------------
# dead code removed
# --------------------------------------------------------------------------

def test_dead_code_removed():
    for name in ("reset_row_sort", "_build_table_rows", "_build_table_columns"):
        assert not hasattr(Tableview, name)


# --------------------------------------------------------------------------
# column ids after a deletion
# --------------------------------------------------------------------------

def test_insert_column_after_delete_keeps_ids_unique(root):
    tv = _make_table(root)
    tv.delete_column(index=0)
    new = tv.insert_column("end", "D")
    tv.fill_empty_columns("d")
    cells = tv.view.set(tv.tablerows[0].iid)
    shown = {tv.view.heading(c, "text"): v for c, v in cells.items()}
    assert shown == {"B": "b1", "C": "c1", "D": "d"}
    tv.delete_column(cid=new.cid)
    assert [c.headertext for c in tv.tablecolumns] == ["B", "C"]


def test_autofit_and_autoalign_after_delete(root):
    row = ["x", "a value that needs a much wider column", 12, "text"]
    tv = Tableview(root, coldata=list("ABCD"), rowdata=[row], autofit=True)

    def layout():
        return {c.headertext: (tv.view.column(c.cid, "width"), str(tv.view.column(c.cid, "anchor")))
                for c in tv.tablecolumns}

    before = layout()
    tv.delete_column(index=0)
    tv.autofit_columns()
    tv.autoalign_columns()
    assert layout() == {name: before[name] for name in "BCD"}


# --------------------------------------------------------------------------
# pagination navigation buttons (glyph icons + boundary-disable)
# --------------------------------------------------------------------------

def _make_paginated_table(root):
    # pagesize=2 over 6 rows -> 3 pages, so every boundary is reachable.
    return Tableview(
        root,
        coldata=["A", "B"],
        rowdata=[[f"a{i}", f"b{i}"] for i in range(6)],
        paginated=True,
        pagesize=2,
    )


def _nav_disabled(tv):
    return {
        "first": tv._pagefirst.instate(["disabled"]),
        "prev": tv._pageprev.instate(["disabled"]),
        "next": tv._pagenext.instate(["disabled"]),
        "last": tv._pagelast.instate(["disabled"]),
    }


def test_pagination_nav_buttons_are_ghost_icon_buttons(root):
    tv = _make_paginated_table(root)
    for btn in (tv._pagefirst, tv._pageprev, tv._pagenext, tv._pagelast):
        # apply_icon derives an ``Icon<hash>.`` style off the ghost base.
        assert "Ghost.TButton" in str(btn.cget("style"))


def test_pagination_first_page_disables_backward(root):
    tv = _make_paginated_table(root)
    tv.goto_first_page()
    state = _nav_disabled(tv)
    assert state["first"] and state["prev"]
    assert not state["next"] and not state["last"]


def test_pagination_last_page_disables_forward(root):
    tv = _make_paginated_table(root)
    tv.goto_last_page()
    state = _nav_disabled(tv)
    assert state["next"] and state["last"]
    assert not state["first"] and not state["prev"]


def test_pagination_middle_page_all_enabled(root):
    tv = _make_paginated_table(root)
    tv.goto_first_page()
    tv.goto_next_page()  # page 2 of 3
    assert not any(_nav_disabled(tv).values())


@pytest.mark.parametrize("paginated", [False, True])
@pytest.mark.parametrize("searched", [False, True])
def test_filter_to_selected_rows_keeps_only_the_selection(root, paginated, searched):
    tv = Tableview(root, coldata=["n"], rowdata=[["a1"], ["a2"], ["a3"], ["a4"], ["b"]],
                   paginated=paginated, pagesize=2)
    if searched:
        tv.search_table_data("a")
    tv.view.selection_set(tv.tablerows_visible[1].iid)
    tv.filter_to_selected_rows()
    assert [r.values[0] for r in tv.tablerows_filtered] == ["a2"]
    assert [r.values[0] for r in tv.tablerows_visible] == ["a2"]


# --------------------------------------------------------------------------
# verb-rename slice: canonical names + deprecated aliases
# --------------------------------------------------------------------------

def test_row_move_verb_is_consistent(root):
    """`move_selected_row_down` matches move_selected_row_up; old name warns."""
    import warnings
    tv = _make_table(root)
    assert hasattr(tv, "move_selected_row_down")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        tv.move_row_down()  # no selection -> no-op, but must warn
    assert any(issubclass(w.category, DeprecationWarning) for w in caught)


@pytest.mark.parametrize("selected, up, down", [
    ("a", "abcd", "bacd"),
    ("d", "abdc", "abcd"),
    ("ab", "abcd", "cabd"),
    ("bc", "bcad", "adbc"),
    ("ad", "abdc", "bacd"),
    ("abcd", "abcd", "abcd"),
])
def test_move_selected_rows_one_position(root, selected, up, down):
    for move, expected in (("move_selected_row_up", up), ("move_selected_row_down", down)):
        tv = Tableview(root, coldata=["n"], rowdata=[["a"], ["b"], ["c"], ["d"]])
        tv.view.selection_set([r.iid for r in tv.tablerows if r.values[0] in selected])
        getattr(tv, move)()
        assert "".join(r.values[0] for r in tv.tablerows) == expected, move


def test_column_show_verb_is_consistent(root):
    """`show_selected_column` replaces the odd `unhide` verb; old name warns."""
    import warnings
    tv = _make_table(root)
    assert hasattr(tv, "show_selected_column")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        tv.unhide_selected_column()
    assert any(issubclass(w.category, DeprecationWarning) for w in caught)


def test_get_columns_deprecated_for_tablecolumns_property(root):
    import warnings
    tv = _make_table(root)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        cols = tv.get_columns()
    assert any(issubclass(w.category, DeprecationWarning) for w in caught)
    assert cols == tv.tablecolumns


# --------------------------------------------------------------------------
# header sort indicator: font-glyph icon instead of an ASCII arrow
# --------------------------------------------------------------------------

def test_sort_shows_glyph_icon_not_ascii_arrow(root):
    tv = _make_table(root)
    cid = tv.tablecolumns[0].cid
    assert tv.view.heading(cid, "image") in ("", ())      # none before sort
    tv.sort_column_data(cid=cid, sort=0)                    # ascending
    img = tv.view.heading(cid, "image")
    assert img                                              # a glyph image now
    # trailing transparent pad so the glyph doesn't butt against the text
    name = img if isinstance(img, str) else img[0]
    assert int(tv.tk.call("image", "width", name)) > int(
        tv.tk.call("image", "height", name)
    )
    text = tv.view.heading(cid, "text")
    assert "⬆" not in text and "⬇" not in text   # no ⬆/⬇ in the text
    tv._column_sort_header_reset()
    assert tv.view.heading(cid, "image") in ("", ())       # cleared on reset


# --------------------------------------------------------------------------
# right-click menus use the themed ttk.Menu (not raw tk.Menu)
# --------------------------------------------------------------------------

def test_rightclick_menus_are_themed(root):
    """The top-level cell/header menus must be themed like their cascades
    (they were raw tk.Menu -> OS colors, mismatched with the ttk.Menu submenus)."""
    tv = Tableview(root, coldata=["A", "B"], rowdata=[[1, 2]],
                   disable_right_click=False)
    root.update_idletasks()
    ref = ttk.Menu(root)  # a themed ttkbootstrap Menu
    root.update_idletasks()
    for menu in (tv._rightclickmenu_cell, tv._rightclickmenu_head):
        assert isinstance(menu, ttk.Menu)
        # themed background matches a plain ttk.Menu (not the OS "SystemMenu")
        assert str(menu.cget("background")) == str(ref.cget("background"))
        assert str(menu.cget("activebackground")) == str(ref.cget("activebackground"))


# --------------------------------------------------------------------------
# context-menu labels are plain text (no non-cross-platform glyphs)
# --------------------------------------------------------------------------

def test_menu_labels_have_no_decorative_glyphs(root):
    """The ⬆/↑/🞨/⧨/... label prefixes weren't font-guaranteed cross-platform
    and are removed; labels are the plain (translatable) text."""
    tv = _make_table(root)
    glyphs = set("⬆⬇↑↓⤒⤓◧◫◨🞨⇅⧨↔⇵↦→←⇤⇥±⇄◑⎌")
    for menu in (tv._rightclickmenu_cell, tv._rightclickmenu_head):
        for i in range(menu.index("end") + 1):
            try:
                label = menu.entrycget(i, "label")
            except Exception:
                continue
            assert not (set(label) & glyphs), f"decorative glyph in menu label: {label!r}"
    # (the first header entry, "Reset table", is covered by the glyph check above;
    # no literal-text assertion here -- the label is localized, so it varies by
    # the active MessageCatalog locale.)


# --------------------------------------------------------------------------
# configure/cget query parity
# --------------------------------------------------------------------------

def test_configure_query_returns_spec(root):
    # Regression: configure() computed the query result and dropped it
    # (no ``return``), so every query answered None.
    tv = _make_table(root)
    spec = tv.configure("height")
    assert spec is not None and spec[0] == "height"


def test_configure_no_args_returns_option_dict(root):
    tv = _make_table(root)
    options = tv.configure()
    assert isinstance(options, dict)
    assert "height" in options
    assert "pagesize" in options


def test_pagesize_configure_and_cget_parity(root):
    # ``pagesize`` was settable via configure(pagesize=...) but raised
    # "unknown option" on every query form.
    tv = _make_table(root)
    tv.configure(pagesize=5)
    assert tv.cget("pagesize") == 5
    assert tv.configure("pagesize")[-1] == 5
    assert tv["pagesize"] == 5


def test_cget_routes_to_view_with_frame_fallback(root):
    tv = _make_table(root)
    tv.configure(height=4)             # a Treeview option (rows)
    assert tv.cget("height") == 4      # read back from the view, not the frame
    tv.configure(relief="solid")       # a frame-only option
    assert str(tv.cget("relief")) == "solid"


def test_style_stays_on_the_wrapper_frame(root):
    # The theme walk reads cget("style") off the wrapper; it must keep
    # reporting the frame's style, not the inner Treeview's.
    tv = _make_table(root)
    assert str(tv.cget("style")) != str(tv.view.cget("style"))


def test_get_column_by_visible_index(root):
    tv = Tableview(root, coldata=["a", "b", "c"], rowdata=[(1, 2, 3)])
    assert tv.get_column(index=1, visible=True).headertext == "b"
    tv.get_column(index=0).hide()
    assert tv.get_column(index=0, visible=True).headertext == "b"
    assert tv.get_column(index=2, visible=True) is None


def _shown(tv):
    return [column.headertext for column in tv.tablecolumns_visible]


@pytest.mark.parametrize("kind", [str, int])
def test_methods_accept_the_cid_of_a_column(root, kind):
    """``TableColumn.cid`` is a string; the methods take it or an integer."""
    tv = _make_table(root)
    column = tv.tablecolumns[1]
    cid = kind(column.cid)

    assert tv.get_column(cid=cid) is column
    tv.move_column_left(cid=cid)
    assert _shown(tv) == ["B", "A", "C"]
    tv.move_column_right(cid=cid)
    assert _shown(tv) == ["A", "B", "C"]
    tv.move_column_to_first(cid=cid)
    assert _shown(tv) == ["B", "A", "C"]
    tv.move_column_to_last(cid=cid)
    assert _shown(tv) == ["A", "C", "B"]
    tv.hide_selected_column(cid=cid)
    assert _shown(tv) == ["A", "C"]
    tv.show_selected_column(cid=cid)
    assert _shown(tv) == ["A", "B", "C"]
    tv.filter_column_to_value(cid=cid, value="b2")
    assert [row.values[1] for row in tv.tablerows_visible] == ["b2"]


@pytest.mark.parametrize("cid", [99, "99", "no such column"])
def test_get_column_returns_none_for_an_unknown_cid(root, cid):
    assert _make_table(root).get_column(cid=cid) is None


@pytest.mark.parametrize(
    "cells, ascending",
    [
        ([2.5, "", 1.5], ["", 1.5, 2.5]),
        ([2, None, 1], [None, 1, 2]),
        ([10, "n/a", "9"], ["9", 10, "n/a"]),
        ([1.7, "1", 1.2], ["1", 1.2, 1.7]),
    ],
)
def test_sort_column_with_mixed_or_missing_values(root, cells, ascending):
    tv = Tableview(root, coldata=["v"], rowdata=[[c] for c in cells])
    tv.sort_column_data(cid=0, sort=0)
    assert [row.values[0] for row in tv.tablerows] == ascending
    tv.sort_column_data(cid=0, sort=1)
    assert [row.values[0] for row in tv.tablerows] == ascending[::-1]


def test_sort_inserted_column_with_a_full_row_first(root):
    tv = Tableview(root, coldata=["name"], rowdata=[["b"], ["a"]])
    tv.insert_column("end", "score")
    tv.insert_row(0, ["c", 3.5])
    tv.sort_column_data(cid=1, sort=0)
    assert [row.values[1] for row in tv.tablerows] == ["", "", 3.5]


@pytest.mark.parametrize(
    "cells, ascending",
    [
        ([3.0, float("nan"), 1.0, 2.0], ["nan", "1.0", "2.0", "3.0"]),
        ([3, float("nan"), 1, "n/a", 2], ["nan", "1", "2", "3", "n/a"]),
        ([3, "nan", 1, None, 2, 0], ["nan", "None", "0", "1", "2", "3"]),
        (["bob", float("nan"), "Al"], ["nan", "Al", "bob"]),
    ],
)
def test_sort_column_puts_nan_with_the_blank_cells(root, cells, ascending):
    tv = Tableview(root, coldata=["v"], rowdata=[[c] for c in cells])
    tv.sort_column_data(cid=0, sort=0)
    assert [str(row.values[0]) for row in tv.tablerows] == ascending
    tv.sort_column_data(cid=0, sort=1)
    missing = [v for v in ascending if v in ("nan", "None")]
    present = ascending[len(missing):]
    assert [str(row.values[0]) for row in tv.tablerows] == present[::-1] + missing
