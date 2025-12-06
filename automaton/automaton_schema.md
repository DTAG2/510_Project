# PDA Data Structure Schema

**EECS 510 - Theory of Computing**
**Daniel Gonzales and Sina Asheghalishahi | November 2025**

---

## File Format

| Line | Content | Example |
|------|---------|---------|
| 1 | States (space-separated) | `q0 q1` |
| 2 | Input alphabet | `0 1 2 3 4 5 6 7 8 9 + - * / ( )` |
| 3 | Stack alphabet | `E E' T T' F D 0 1 2 3 4 5 6 7 8 9 + - * / ( )` |
| 4 | Start state | `q0` |
| 5 | Accept states | `q1` |
| 6+ | Transitions | `q1 λ E TE' q1` |

---

## Transition Format

`from_state input_symbol stack_pop stack_push to_state`

- Uses `λ` for no input consumed, or empty stack/push nothing
- Push order: leftmost symbol ends on top

**Examples:**
- `q0 λ λ E q1` — Initialize: push E onto empty stack
- `q1 λ E TE' q1` — Expand E → TE'
- `q1 5 5 λ q1` — Match terminal: read 5, pop 5

---

## Acceptance

Accept when in accept state with all input consumed and stack empty.
