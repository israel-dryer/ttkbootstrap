# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **DateEntry in the readonly and disabled state** | Fix  |
| **Meter values outside the range**               | Fix  |
| **Tableview `get_column` by visible index**      | Fix  |
| **Tableview methods with the `cid` of a column** | Fix  |
| **Meter `meter_type` after construction**        | Fix  |
| **Floodgauge `start` while it runs**             | Fix  |

No API breaks.

---

## DateEntry in the readonly and disabled state *(Fix)*

After `configure(state="readonly")` or `configure(state="disabled")`,
`set_date` and `clear` did not change the field, and a date picked in the popup
of a readonly field was lost. The field now shows the new date and keeps its
state.

**Affected**: `DateEntry` widgets that set `state` with `configure`.
(#1373, by @M-Colley)

## Meter values outside the range *(Fix)*

A value below `amount_min` drew an almost full ring, and a value above
`amount_total` drew into the gap of a `semi` meter. The arc now stops at the
ends of the range. The label still shows the real value.

**Affected**: `Meter` with `amount_used` below `amount_min` or above
`amount_total`. (#1374, by @M-Colley)

## Tableview `get_column` by visible index *(Fix)*

`get_column(index=i, visible=True)` returned `None` for every column and raised
`IndexError` for an index out of range. It now returns the column at that
position in the view, or `None` if there is none.

**Affected**: `Tableview.get_column` called with `visible=True`.
(#1375, by @M-Colley)

## Tableview methods with the `cid` of a column *(Fix)*

`TableColumn.cid` is a string, and several methods found only an integer id.
`get_column(cid=column.cid)` returned `None`, and moving, hiding, showing or
filtering a column by its `cid` raised `AttributeError`. Both forms now work.

**Affected**: `Tableview.get_column`, `move_column_*`, `hide_selected_column`,
`show_selected_column` and `filter_column_to_value` called with `column.cid`.
(#1379)

## Meter `meter_type` after construction *(Fix)*

`configure(meter_type="semi")` changed the option, and the meter stayed a full
circle. The arc now follows the new type. An `arc_offset` or `arc_range` that
you set is kept.

**Affected**: `Meter` widgets that change `meter_type` with `configure`.
(#1376, by @M-Colley)

## Floodgauge `start` while it runs *(Fix)*

Each further call of `start` added an animation loop, so the gauge advanced
faster with every call. A call now restarts the animation with the new
interval, also when it comes from a trace on the gauge's variable.

**Affected**: `Floodgauge` widgets that call `start` again before `stop`.
(#1377, by @M-Colley; #1378)
