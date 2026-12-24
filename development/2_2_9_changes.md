# ttkbootstrap 2.2.9 — notable changes

Changes since **2.2.8**. Released 2026-12-24.

| Area                                                   | Kind                  |
|--------------------------------------------------------|-----------------------|
| **Tableview deletion by index**                        | Fix, behavior change  |
| **Tableview deletion of rows and columns out of view** | Fix                   |
| **Tableview "move up" and "move down"**                | Fix                   |
| **Tableview columns after a deletion**                 | Fix                   |
| **Tableview "show only select rows"**                  | Fix                   |

**Check your code if you call `delete_row(index, visible=False)`:** the index
now starts at 0, not 1. Code that passes a 1-based index deletes the next row
until you subtract 1.

---

## Tableview deletion by index *(Fix, behavior change)*

`delete_rows(indices=[0, 1])` and `delete_columns(indices=[0, 1])` deleted the
first and third items. With `visible=False`, `delete_row` counted from 1 and
only worked in the first table created, and the column methods did nothing.
Indices now start at 0 and refer to the table as it was before the call. An
out-of-range index with `visible=False` raises `IndexError`.

**Affected**: `delete_row`, `delete_rows`, `delete_column` and
`delete_columns` called with an index. (#1366, #1370, by @M-Colley)

## Tableview deletion of rows and columns out of view *(Fix)*

Deleting a row found by a search left it in the table, and the next reset,
search or sort raised `TclError`. Deleting a row on another page, or a hidden
column, raised too.

**Affected**: row and column deletion, including the right-click menus.
(#1365, #1370, by @M-Colley)

## Tableview "move up" and "move down" *(Fix)*

"Move up" sent the first row to second from last, and "move down" did nothing
for two adjacent rows. Selected rows now move one position and stop at the edge.

**Affected**: `move_selected_row_up`, `move_selected_row_down` and the row menu.
(#1367, #1370, by @M-Colley)

## Tableview columns after a deletion *(Fix)*

After a column was deleted, `insert_column` could hide another column's data,
and `autofit_columns` and `autoalign_columns` changed the wrong columns.

**Affected**: tables that delete columns after they are built. (#1368, #1370,
by @M-Colley)

## Tableview "show only select rows" *(Fix)*

In a filtered table with pagination, matches from other pages stayed in view.

**Affected**: `filter_to_selected_rows` and the cell menu. (#1369, #1370, by
@M-Colley)
