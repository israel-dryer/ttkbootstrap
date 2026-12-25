# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Released 2026-12-25.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **DateEntry in the readonly and disabled state** | Fix  |
| **Meter values outside the range**               | Fix  |
| **Meter `meter_type` after construction**        | Fix  |
| **Floodgauge `start` while it runs**             | Fix  |
| **Tableview `get_column` by visible index**      | Fix  |
| **Tableview methods with the `cid` of a column** | Fix  |

No API breaks.

---

## DateEntry in the readonly and disabled state *(Fix)*

After `configure(state="readonly")` or `configure(state="disabled")`, the field
ignored `set_date`, `clear`, a new `date_format` and a date picked in the popup.
It now updates and keeps its state. (#1373, by @M-Colley)

## Meter values outside the range *(Fix)*

A value below `amount_min` drew a wrong arc, almost a full ring when just below,
and a value above `amount_total` drew into the gap of a `semi` meter. The arc now
stops at the ends of the range; the label still shows the real value. (#1374, by
@M-Colley)

## Meter `meter_type` after construction *(Fix)*

`configure(meter_type=...)` did not redraw the arc for the new type. It now does,
and keeps an `arc_offset` or `arc_range` that you set. (#1376, by @M-Colley)

## Floodgauge `start` while it runs *(Fix)*

Each extra call to `start` made the gauge run faster. It now restarts the
animation with the new interval. (#1377, by @M-Colley; #1378)

## Tableview `get_column` by visible index *(Fix)*

`get_column(index=i, visible=True)` never returned a column. It now returns the
one at that position, or `None` if there is none. (#1375, by @M-Colley)

## Tableview methods with the `cid` of a column *(Fix)*

With `cid=column.cid`, `get_column` returned `None`, and `move_column_*`,
`hide_selected_column`, `show_selected_column` and `filter_column_to_value`
raised `AttributeError`. They now accept the id as a string or an integer.
(#1379)
