# Arithmetic Expression Language - Formal Description

**Course:** EECS 510 - Theory of Computing
**Project:** Final Project - Part 1
**Author:** Daniel Gonzales and Sina Asheghalishahi
**Date:** November 2025

---

## 1. Purpose and Intent

### Overview
This formal language recognizes valid arithmetic expressions composed of single-digit integers and the four basic arithmetic operators (addition, subtraction, multiplication, and division). The language is designed to accept well-formed mathematical expressions while enforcing proper operator precedence and structural validity.

### Structure
The Arithmetic Expression Language is a **context-free language** that requires a Pushdown Automaton (PDA) for recognition due to the need to track nested parenthetical expressions. The language enforces the following structural requirements:

1. **Balanced Parentheses**: Every opening parenthesis `(` must have a corresponding closing parenthesis `)`
2. **Operator Precedence**: Multiplication (`*`) and division (`/`) have higher precedence than addition (`+`) and subtraction (`-`)
3. **Syntactic Validity**: Operators must appear between operands, not at the beginning or end of expressions
4. **Proper Nesting**: Parentheses can be nested to any depth, requiring stack-based tracking

### Purpose
The primary purposes of this language are:

- **Educational**: Demonstrate the application of formal language theory to a practical, recognizable problem domain
- **Computational**: Provide a foundation for expression parsing and evaluation systems
- **Theoretical**: Illustrate the necessity of context-free grammars and pushdown automata for languages with nested structures
- **Practical**: Model the first stage of arithmetic expression processing found in compilers and interpreters


---

## 2. Alphabet 

The alphabet Σ of the Arithmetic Expression Language consists of **16 symbols** organized into three categories:

### Digit Symbols 
```
0, 1, 2, 3, 4, 5, 6, 7, 8, 9
```

### Operator Symbols 
```
+  (addition)
-  (subtraction)
*  (multiplication)
/  (division)
```

### Grouping Symbols 
```
(  (left parenthesis)
)  (right parenthesis)
```

### Formal Notation
Σ = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, +, -, *, /, (, )}

### Language Definition
L(G) = { w ∈ Σ* | S ⇒* w }

where G = (V, Σ, R, S) is the CFG defined in `grammar.md`, with S = E as the start symbol.

**Note**: This language is restricted to single-digit integers (0-9) for simplicity. Multi-digit numbers, decimal points, and whitespace are not part of the alphabet and are therefore invalid.

---

## 3. Semantics and Validity Rules

### Valid String Formation Rules

A string w ∈ Σ* is in the language L if and only if it satisfies all of the following conditions:

1. **Parenthesis Matching**:
   - Every `(` has exactly one matching `)`
   - Every `)` has exactly one matching `(`
   - At no point while reading left-to-right should the count of `)` exceed the count of `(`

2. **Operator Placement**:
   - An operator (+, -, *, /) must be preceded and followed by either:
     - A digit (0-9), OR
     - A valid parenthetical expression
   - No operator can appear at the start or end of the entire expression
   - No two operators can appear consecutively without an operand between them

3. **Operand Requirements**:
   - Digits can stand alone as complete expressions
   - Digits can appear adjacent to operators or parentheses
   - Parenthetical expressions must contain a valid expression inside

4. **Expression Structure**:
   - Empty strings are **not valid**
   - A single digit is a valid minimal expression
   - Expressions must follow the pattern: `operand operator operand`
   - Nested expressions must be properly enclosed

5. **Operator Precedence** (for semantic interpretation):
   - `*` and `/` bind more tightly than `+` and `-`
   - Operations of equal precedence are evaluated left-to-right
   - Parentheses override default precedence

---

## 4. Examples

### Valid Strings (Accepted by the Language)

| Expression | Explanation |
|------------|-------------|
| `5` | Single digit is the simplest valid expression |
| `2+3` | Binary operation with two operands |
| `7-4` | Subtraction operation |
| `6*8` | Multiplication operation |
| `9/3` | Division operation |
| `(5)` | Parenthesized single digit is valid |
| `(2+3)` | Parenthesized addition |
| `2+3*4` | Mixed operators (evaluates as 2+(3*4) due to precedence) |
| `(2+3)*4` | Parentheses override precedence (evaluates as (5)*4) |
| `((5))` | Nested parentheses around single digit |
| `(2+3)*(4+5)` | Two parenthetical expressions with operator between them |
| `1+2+3` | Multiple operations (left-to-right evaluation) |
| `8/(2+2)` | Division with parenthetical expression as divisor |
| `((3+5)*2)/4` | Deeply nested expression with multiple precedence levels |
| `9-3-2` | Chained subtraction (evaluates as (9-3)-2) |

### Invalid Strings (Rejected by the Language)

| Expression | Reason for Rejection |
|------------|---------------------|
| `` (empty) | Empty string is not a valid expression |
| `+5` | Operator at the beginning without left operand |
| `5+` | Operator at the end without right operand |
| `2++3` | Consecutive operators without operand between them |
| `2 + 3` | Whitespace is not in the alphabet |
| `*5` | Operator without left operand |
| `5/` | Operator without right operand |
| `(2+)` | Incomplete expression inside parentheses |
| `(2+3` | Unmatched opening parenthesis |
| `2+3)` | Unmatched closing parenthesis |
| `)(3+2` | Parentheses in wrong order |
| `((2+3)` | Missing closing parenthesis |
| `2+3)*4` | Extra closing parenthesis |
| `(` | Standalone opening parenthesis |
| `)` | Standalone closing parenthesis |
| `12+3` | Multi-digit number (1 and 2 are separate, creates invalid structure) |
| `3.5+2` | Decimal point not in alphabet |
| `a+b` | Letters not in alphabet |
| `2+-3` | Consecutive operators (even though mathematically meaningful) |
| `5 * 5` | Contains spaces which are not in the alphabet |

### Edge Cases

| Expression | Status | Notes |
|------------|--------|-------|
| `0` | Valid | Zero is a valid single-digit expression |
| `0+0` | Valid | Operations with zero are syntactically valid |
| `(((9)))` | Valid | Arbitrarily deep nesting is allowed |
| `1+2*3+4` | Valid | Complex precedence (evaluates as 1+(2*3)+4) |
| `9/0` | Valid | Syntactically valid (semantic division by zero is not checked) |

---

## 5. Computational Complexity

**Language Class**: Context-Free Language (CFL)

**Automaton Required**: Pushdown Automaton (PDA)

**Justification**: The language cannot be recognized by a finite automaton because:
- Parentheses can be nested to arbitrary depth
- A stack is required to match opening and closing parentheses
- The language exhibits the characteristic "counting" property that distinguishes CFLs from regular languages

**Pumping Lemma**: This language satisfies the pumping lemma for context-free languages but **not** the pumping lemma for regular languages, confirming it is context-free but not regular.

---

## Summary

The Arithmetic Expression Language is a well-defined context-free language that models simple mathematical expressions with operator precedence and parenthetical grouping. Its alphabet consists of digits 0-9 and operators +, -, *, /, (, ), and its semantics require proper operator placement and balanced parentheses. The language requires a Pushdown Automaton (PDA) for recognition due to the nested structure of parenthetical expressions.
