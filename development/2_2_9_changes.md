# ttkbootstrap 2.2.9: notable changes

Changes since **2.2.8**.

| Area                                                         | Kind |
|--------------------------------------------------------------|------|
| **Tableview deletion of rows and columns out of view**       | Fix  |
| **Tableview deletion by index**                              | Fix  |
| **Tableview "move up" and "move down"**                      | Fix  |
| **Tableview columns after a deletion**                       | Fix  |
| **Tableview "show only select rows"**                        | Fix  |

One call changes its meaning: `delete_row(index, visible=False)` counts from 0.

---

## Tableview deletion of rows and columns out of view *(Fix)*

Deleting a `Tableview` row that a search had matched left the row in the
table, and the next reset, search or sort raised `TclError`. Deleting a row on
another page, or a hidden column, raised too. All of these deletions now work.

**Affected**: `delete_row`, `delete_rows`, `delete_column`, `TableRow.delete`, and the
"delete selected rows" menu entry. (#1370)

## Tableview deletion by index *(Fix)*

`delete_rows(indices=[0, 1])` and `delete_columns(indices=[0, 1])` deleted the
first and the third item. With `visible=False`, `delete_row` counted from 1 and
only in the first table of the process, and the column methods did nothing.
All indices now refer to the table before the call and start at 0. Code that
passed a 1-based index with `visible=False` must subtract 1.

**Affected**: `delete_row`, `delete_rows`, `delete_column` and `delete_columns`. (#1370)

## Tableview "move up" and "move down" *(Fix)*

"Move up" on the first row sent it to the second to last position. "Move
down" on two adjacent rows changed nothing. Selected rows now move one
position and stop at the edge.

**Affected**: `move_selected_row_up`, `move_selected_row_down` and the row menu entries. (#1370)

## Tableview columns after a deletion *(Fix)*

`insert_column` after `delete_column` reused the id of a remaining column, so
the table showed one heading twice and lost a column of data.
`autofit_columns` and `autoalign_columns` changed the wrong columns after a
deletion. Both are fixed.

**Affected**: tables that delete columns after `build_table_data`. (#1370)

## Tableview "show only select rows" *(Fix)*

In a searched or column-filtered table with pagination, the matches of the
other pages stayed next to the selected rows. Only the selected rows remain.

**Affected**: `filter_to_selected_rows` and the cell menu entry. (#1370)
