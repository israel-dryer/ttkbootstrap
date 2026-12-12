# ttkbootstrap 2.2.8 — notable changes

Changes since **2.2.7**. Released 2026-12-12.

| Area                                         | Kind |
|----------------------------------------------|------|
| **Treeview cell padding on Tk 9**            | Fix  |
| **Treeview column separators on Tk 9**       | Fix  |

No API breaks.

---

## Treeview cell padding on Tk 9 *(Fix)*

On Tk 9, `Treeview` and `Tableview` cells had no padding, so text that didn't
fit ran straight into the next column, and `Treeview.Cell` `padding` had no
effect. Cells get Tk's default padding back, and the `Treeview.Cell` option
works again. Tk 8.6 was not affected.

**Affected**: every `Treeview` and `Tableview` on Tk 9. (#1360, by @6801318d8d)

## Treeview column separators on Tk 9 *(Fix)*

Tk 9's column separators (`tree.column(c, separator=True)`) were drawn in the
body color and could not be seen. They are now drawn in the widget's border
color.

**Affected**: `Treeview` and `Tableview` columns with `separator=True` on Tk 9.
(#1361, by @6801318d8d)
