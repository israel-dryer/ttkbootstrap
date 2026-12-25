# ttkbootstrap 2.2.11 — notable changes

Changes since **2.2.10**.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **Tableview sort with blank or mixed cells**     | Fix  |
| **Tableview sort with NaN cells**                | Fix  |

No API breaks.

---

## Tableview sort with blank or mixed cells *(Fix)*

Sorting a column that held blank cells, `None` or a mix of numbers and text
raised an error, and a mix of floats and numeric strings was sorted by the whole
number only. Blank cells now sort first, then numbers by value, then text. (by
@M-Colley)

## Tableview sort with NaN cells *(Fix)*

Sorting a column that held NaN, such as a pandas column with missing numbers,
gave a wrong order. NaN now sorts with the blank cells. (#1381, by @israel-dryer)
