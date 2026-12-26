# ttkbootstrap 2.2.12 — notable changes

Changes since **2.2.11**. Released 2026-12-26.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **`Querybox` cancel after a rejected value**     | Fix  |
| **`ToastNotification.show_toast` called again**  | Fix  |

No API breaks.

---

## `Querybox` cancel after a rejected value *(Fix)*

`get_integer`, `get_float` and `get_item` returned the rejected value when the
dialog was then cancelled. They now return `None`. (#1383, by @M-Colley)

## `ToastNotification.show_toast` called again *(Fix)*

Showing an open toast again left the first popup on screen for good, and showing
it during the fade-out closed the new popup. The new popup now replaces the old
one. (#1384, by @M-Colley)
