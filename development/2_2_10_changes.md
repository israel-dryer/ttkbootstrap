# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                                      | Kind |
|-------------------------------------------|------|
| **Meter `meter_type` after construction** | Fix  |

No API breaks.

---

## Meter `meter_type` after construction *(Fix)*

`configure(meter_type="semi")` changed the option, and the meter stayed a full
circle. The arc now follows the new type. An `arc_offset` or `arc_range` that
you set is kept.

**Affected**: `Meter` widgets that change `meter_type` with `configure`.
(#1376, by @M-Colley)
