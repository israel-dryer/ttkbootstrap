# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                               | Kind |
|------------------------------------|------|
| **Meter values outside the range** | Fix  |

No API breaks.

---

## Meter values outside the range *(Fix)*

A value below `amount_min` drew an almost full ring, and a value above
`amount_total` drew into the gap of a `semi` meter. The arc now stops at the
ends of the range. The label still shows the real value.

**Affected**: `Meter` with `amount_used` below `amount_min` or above
`amount_total`. (#1374, by @M-Colley)
