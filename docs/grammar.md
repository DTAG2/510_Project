# Context-Free Grammar for Arithmetic Expressions

**EECS 510 - Theory of Computing**  
**Daniel Gonzales and Sina Asheghalishahi | November 2025**

---

## Grammar Definition

**Type:** Context-Free Grammar (CFG)

### Components

**G = (V, Σ, R, S)** where:

- **V** = { E, E', T, T', F, D } (non-terminals)  
- **Σ** = { 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, +, -, *, /, (, ) } (terminals)  
- **S** = E (start symbol)  
- **R** = production rules (below)

> Note: This grammar generates the same language described in `language_description.md`: single-digit operands, the four basic operators, and balanced parentheses with operator precedence.

---

## Production Rules

### High-level idea

- `E` (Expression): handles `+` and `-`
- `E'` (Expression tail): “zero or more (+/- term)”  
- `T` (Term): handles `*` and `/`
- `T'` (Term tail): “zero or more (*// factor)”
- `F` (Factor): digit or parenthesized expression
- `D` (Digit): terminal digits `0`–`9`

### Formal Rules

```text
E   → T E'
E'  → + T E' 
     | - T E' 
     | λ

T   → F T'
T'  → * F T'
     | / F T'
     | λ

F   → ( E ) 
     | D

D   → 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
