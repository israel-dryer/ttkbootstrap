# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                                 | Kind |
|--------------------------------------|------|
| **Floodgauge `start` while it runs** | Fix  |

No API breaks.

---

## Floodgauge `start` while it runs *(Fix)*

Each further call of `start` added an animation loop, so the gauge advanced
faster with every call. A call now restarts the animation with the new
interval.

**Affected**: `Floodgauge` widgets that call `start` again before `stop`.
(#1377, by @M-Colley)
