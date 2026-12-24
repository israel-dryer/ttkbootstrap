# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                                        | Kind |
|---------------------------------------------|------|
| **Tableview `get_column` by visible index** | Fix  |

No API breaks.

---

## Tableview `get_column` by visible index *(Fix)*

`get_column(index=i, visible=True)` returned `None` for every column and raised
`IndexError` for an index out of range. It now returns the column at that
position in the view, or `None` if there is none.

**Affected**: `Tableview.get_column` called with `visible=True`.
(#1375, by @M-Colley)
