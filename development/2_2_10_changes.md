# ttkbootstrap 2.2.10 — notable changes

Changes since **2.2.9**. Unreleased.

| Area                                             | Kind |
|--------------------------------------------------|------|
| **DateEntry in the readonly and disabled state** | Fix  |

No API breaks.

---

## DateEntry in the readonly and disabled state *(Fix)*

After `configure(state="readonly")` or `configure(state="disabled")`,
`set_date` and `clear` did not change the field, and a date picked in the popup
of a readonly field was lost. The field now shows the new date and keeps its
state.

**Affected**: `DateEntry` widgets that set `state` with `configure`.
(#1373, by @M-Colley)
