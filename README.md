# Arithmetic Expression PDA

**EECS 510 Final Project** — Daniel Gonzales & Sina Asheghalishahi

---

## Quick Start

```bash
# Test a string
python3 src/accept.py "2+3"

# Use PDA mode
python3 src/accept.py "(5*2)+3" --pda automaton/automaton.txt

# Run test suite
python3 src/test_cases.py
```

---

## Project Structure

```
docs/
  grammar.md                  # Part 2: CFG grammar
  language_description.md     # Part 1: Language definition

automaton/
  510_Final_Proj_Automata.pdf # Part 3: Compiled PDA diagram
  automaton_schema.md         # Part 4: Data structure description
  automaton.tex               # Part 3: PDA diagram source
  automaton.txt               # Part 4: PDA file

src/
  accept.py                 # Part 5: accept(A, w) function
  generate.py               # Random accepted string generator
  test_cases.py             # Test suite
```
