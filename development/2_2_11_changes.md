# ttkbootstrap 2.2.11 — notable changes

Changes since **2.2.10**. Released 2026-12-25.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **Tableview sort with blank or mixed cells**     | Fix  |
| **Tableview sort with NaN cells**                | Fix  |
| **Tableview `fill_empty_columns`**               | Fix  |

No API breaks.

---

## Tableview sort with blank or mixed cells *(Fix)*

Sorting a column of numbers that also held blank cells, `None` or text raised an
error, and floats mixed with numeric strings could sort in the wrong order. Blank
cells now sort first, then numbers, then text. (#1380, by @M-Colley)

## Tableview sort with NaN cells *(Fix)*

A column of numbers with NaN, as pandas uses for missing values, could sort in
the wrong order. NaN now sorts with the blank cells. (#1382, by @israel-dryer)

## Tableview `fill_empty_columns` *(Fix)*

`fill_empty_columns` stopped at the first complete row and left later short rows
unfilled. It now fills every row. (#1380, by @M-Colley)
