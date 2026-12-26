# ttkbootstrap 2.2.12 — notable changes

Changes since **2.2.11**.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **`Querybox` cancel after a rejected value**     | Fix  |
| **`ToastNotification.show_toast` called again**  | Fix  |

No API breaks.

---

## `Querybox` cancel after a rejected value *(Fix)*

`get_integer`, `get_float` and `get_item` returned the rejected input when the
dialog was closed after a failed validation. They now return `None`. (#1383, by
@M-Colley)

## `ToastNotification.show_toast` called again *(Fix)*

Showing a toast that was still open left the first popup on screen for good, and
showing it during the fade-out closed the new popup at once. The new popup now
replaces the old one. (#1384, by @M-Colley)
