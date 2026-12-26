# ttkbootstrap 2.2.12 — notable changes

Changes since **2.2.11**.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **`Querybox` cancel after a rejected value**     | Fix  |

No API breaks.

---

## `Querybox` cancel after a rejected value *(Fix)*

`get_integer`, `get_float` and `get_item` returned the rejected input when the
dialog was closed after a failed validation. They now return `None`. (#1383, by
@M-Colley)
