#!/usr/bin/env python3
"""
EECS 510 - Theory of Computing
Final Project - Part 5: Testing Function

Arithmetic Expression Language Parser

This module provides:
1. A grammar-based recursive descent parser (LL(1))
2. A PDA simulator for loading automaton files
3. Acceptance testing with derivation paths

Grammar (from grammar.md):
    E   → T E'
    E'  → + T E' | - T E' | λ
    T   → F T'
    T'  → * F T' | / F T' | λ
    F   → ( E ) | D
    D   → 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9

Author: Daniel Gonzales and Sina Asheghalishahi
Date: November 2025
"""

import sys
from typing import List, Tuple, Set, Dict, Optional


# =============================================================================
# Grammar Definition
# =============================================================================

GRAMMAR = {
    'E':  [['T', "E'"]],
    "E'": [['+', 'T', "E'"], ['-', 'T', "E'"], ['λ']],
    'T':  [['F', "T'"]],
    "T'": [['*', 'F', "T'"], ['/', 'F', "T'"], ['λ']],
    'F':  [['(', 'E', ')'], ['D']],
    'D':  [['0'], ['1'], ['2'], ['3'], ['4'], ['5'], ['6'], ['7'], ['8'], ['9']],
}

TERMINALS = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '-', '*', '/', '(', ')'}
NON_TERMINALS = {'E', "E'", 'T', "T'", 'F', 'D'}
START_SYMBOL = 'E'


# =============================================================================
# Recursive Descent Parser (Grammar-Based)
# =============================================================================

class GrammarParser:
    """LL(1) Recursive Descent Parser for Arithmetic Expressions"""

    def __init__(self, input_string: str):
        self.input = input_string
        self.pos = 0
        self.derivation = []

    def current(self) -> Optional[str]:
        """Return current input symbol or None if at end"""
        return self.input[self.pos] if self.pos < len(self.input) else None

    def consume(self, expected: str) -> bool:
        """Consume expected terminal symbol"""
        if self.current() == expected:
            self.pos += 1
            return True
        return False

    def parse(self) -> Tuple[bool, List[str]]:
        """Parse the input string and return (success, derivation)"""
        self.derivation = []
        try:
            result = self.parse_E()
            # Must consume entire input
            if result and self.pos == len(self.input):
                return True, self.derivation
            return False, []
        except Exception:
            return False, []

    def parse_E(self) -> bool:
        """E → T E'"""
        self.derivation.append("E → T E'")
        return self.parse_T() and self.parse_E_prime()

    def parse_E_prime(self) -> bool:
        """E' → + T E' | - T E' | λ"""
        if self.current() == '+':
            self.derivation.append("E' → + T E'")
            self.consume('+')
            return self.parse_T() and self.parse_E_prime()
        elif self.current() == '-':
            self.derivation.append("E' → - T E'")
            self.consume('-')
            return self.parse_T() and self.parse_E_prime()
        else:
            self.derivation.append("E' → λ")
            return True  # λ production

    def parse_T(self) -> bool:
        """T → F T'"""
        self.derivation.append("T → F T'")
        return self.parse_F() and self.parse_T_prime()

    def parse_T_prime(self) -> bool:
        """T' → * F T' | / F T' | λ"""
        if self.current() == '*':
            self.derivation.append("T' → * F T'")
            self.consume('*')
            return self.parse_F() and self.parse_T_prime()
        elif self.current() == '/':
            self.derivation.append("T' → / F T'")
            self.consume('/')
            return self.parse_F() and self.parse_T_prime()
        else:
            self.derivation.append("T' → λ")
            return True  # λ production

    def parse_F(self) -> bool:
        """F → ( E ) | D"""
        if self.current() == '(':
            self.derivation.append("F → ( E )")
            self.consume('(')
            if not self.parse_E():
                return False
            return self.consume(')')
        elif self.current() and self.current().isdigit():
            self.derivation.append("F → D")
            return self.parse_D()
        return False

    def parse_D(self) -> bool:
        """D → 0 | 1 | ... | 9"""
        if self.current() and self.current().isdigit():
            digit = self.current()
            self.derivation.append(f"D → {digit}")
            self.consume(digit)
            return True
        return False


def accept_grammar(w: str) -> str:
    """
    Test if the string is accepted by the grammar.

    Args:
        w: Input string to test

    Returns:
        'accept' with derivation or 'reject'
    """
    if not w:
        return "reject"

    # Check all characters are in alphabet
    for c in w:
        if c not in TERMINALS:
            return "reject"

    parser = GrammarParser(w)
    success, derivation = parser.parse()

    if success:
        result = "accept\n"
        result += f"\nInput: '{w}'\n"
        result += f"Leftmost derivation ({len(derivation)} steps):\n"
        for i, step in enumerate(derivation, 1):
            result += f"  {i}. {step}\n"
        return result
    return "reject"


class PDA:
    """Represents a Pushdown Automaton"""

    def __init__(self):
        self.states: Set[str] = set()
        self.input_alphabet: Set[str] = set()
        self.stack_alphabet: Set[str] = set()
        self.start_state: str = ""
        self.accept_states: Set[str] = set()
        self.transitions: List[Dict[str, str]] = []

    def add_transition(self, from_state: str, input_sym: str,
                      stack_pop: str, stack_push: str, to_state: str):
        """Add a transition to the PDA"""
        self.transitions.append({
            'from': from_state,
            'input': input_sym,
            'pop': stack_pop,
            'push': stack_push,
            'to': to_state
        })

    def get_transitions(self, state: str, input_symbol: Optional[str],
                       stack_top: Optional[str]) -> List[Dict[str, str]]:
        """
        Get all valid transitions for the current configuration.

        Args:
            state: Current state
            input_symbol: Current input symbol (or None for epsilon)
            stack_top: Symbol at top of stack (or None if empty)

        Returns:
            List of valid transitions
        """
        valid = []
        for t in self.transitions:
            if t['from'] != state:
                continue
            # Match stack: λ matches empty stack, otherwise must match exactly
            pop_matches = (t['pop'] == 'λ' and stack_top is None) or (t['pop'] == stack_top)
            if not pop_matches:
                continue
            # Match input: λ matches without consuming, otherwise must match exactly
            if t['input'] == 'λ' or (input_symbol and t['input'] == input_symbol):
                valid.append(t)
        return valid


def load_automaton(filepath: str) -> PDA:
    """
    Load a PDA from a text file.

    File format:
        Line 1: States (whitespace-separated)
        Line 2: Input alphabet (whitespace-separated)
        Line 3: Stack alphabet (whitespace-separated)
        Line 4: Start state
        Line 5: Accept states (whitespace-separated)
        Lines 6+: Transitions (from_state input pop push to_state)

    Args:
        filepath: Path to the automaton file

    Returns:
        PDA object representing the automaton

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file format is invalid
    """
    pda = PDA()

    try:
        with open(filepath, 'r') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]

        if len(lines) < 5:
            raise ValueError("Automaton file must have at least 5 lines")

        # Line 1: States
        pda.states = set(lines[0].split())

        # Line 2: Input alphabet
        pda.input_alphabet = set(lines[1].split())

        # Line 3: Stack alphabet
        pda.stack_alphabet = set(lines[2].split())

        # Line 4: Start state
        pda.start_state = lines[3]

        # Line 5: Accept states
        pda.accept_states = set(lines[4].split())

        # Lines 6+: Transitions
        for i, line in enumerate(lines[5:], start=6):
            parts = line.split()
            if len(parts) != 5:
                raise ValueError(f"Line {i}: Transition must have 5 parts, got {len(parts)}")

            from_state, input_sym, stack_pop, stack_push, to_state = parts
            pda.add_transition(from_state, input_sym, stack_pop, stack_push, to_state)

        # Validation
        if pda.start_state not in pda.states:
            raise ValueError(f"Start state '{pda.start_state}' not in states")

        for accept_state in pda.accept_states:
            if accept_state not in pda.states:
                raise ValueError(f"Accept state '{accept_state}' not in states")

        return pda

    except FileNotFoundError:
        raise FileNotFoundError(f"Automaton file not found: {filepath}")
    except Exception as e:
        raise ValueError(f"Error loading automaton: {e}")


class Configuration:
    """Represents a PDA configuration: (state, remaining_input, stack, path)"""

    def __init__(self, state: str, input_pos: int, stack: List[str], path: List[str]):
        self.state = state
        self.input_pos = input_pos  # Position in input string
        self.stack = stack.copy()   # Stack contents (top is at end)
        self.path = path.copy()     # Path of transitions taken

    def __repr__(self):
        stack_str = ''.join(self.stack) if self.stack else 'λ'
        return f"({self.state}, pos={self.input_pos}, stack=[{stack_str}])"


def parse_stack_symbols(symbol_string: str, alphabet: Set[str]) -> List[str]:
    """
    Parse a concatenated string of stack symbols into individual symbols.

    Uses greedy matching with longer symbols first.
    For example, "TE'" with alphabet {"E'", "T", "F"} -> ["T", "E'"]

    Args:
        symbol_string: Concatenated stack symbols
        alphabet: Set of valid stack symbols

    Returns:
        List of individual stack symbols
    """
    if symbol_string == 'λ':
        return []

    # Sort alphabet by length (descending) for greedy matching
    sorted_alphabet = sorted(alphabet, key=len, reverse=True)

    result = []
    i = 0
    while i < len(symbol_string):
        matched = False
        for symbol in sorted_alphabet:
            if symbol_string[i:].startswith(symbol):
                result.append(symbol)
                i += len(symbol)
                matched = True
                break
        if not matched:
            # Single character fallback
            result.append(symbol_string[i])
            i += 1

    return result


def accept(A: PDA, w: str) -> str:
    """
    Test if the PDA accepts the input string.

    Uses breadth-first search to explore all possible execution paths.
    Returns 'accept' with the accepting path if the string is accepted,
    or 'reject' if the string is rejected.

    Args:
        A: The PDA to simulate
        w: The input string to test

    Returns:
        String "accept" with accepting path, or "reject"
    """
    # Initial configuration: start with empty stack
    # The PDA will push the start symbol via initialization transition
    initial_config = Configuration(
        state=A.start_state,
        input_pos=0,
        stack=[],
        path=[]
    )

    # BFS queue for exploring configurations
    queue = [initial_config]
    visited = set()  # To avoid infinite loops
    max_iterations = 100000  # Prevent infinite loops (increased for grammar-based PDA)
    iteration = 0

    while queue and iteration < max_iterations:
        iteration += 1
        config = queue.pop(0)

        # Create a hashable representation for cycle detection
        config_hash = (config.state, config.input_pos, tuple(config.stack))
        if config_hash in visited:
            continue
        visited.add(config_hash)

        # Check if this is an accepting configuration
        # Accept if: in accept state AND input consumed AND stack empty
        if (config.state in A.accept_states and
            config.input_pos == len(w) and
            len(config.stack) == 0):
            return format_accept(config.path, w)

        # Get current input symbol (if any)
        current_input = w[config.input_pos] if config.input_pos < len(w) else None

        # Get stack top (None if empty)
        stack_top = config.stack[-1] if config.stack else None

        # Find all valid transitions
        transitions = A.get_transitions(config.state, current_input, stack_top)

        for trans in transitions:
            # Create new configuration
            new_state = trans['to']
            # Pop the top (unless pop is λ, meaning don't pop)
            if trans['pop'] == 'λ':
                new_stack = config.stack.copy()
            else:
                new_stack = config.stack[:-1]

            # Push symbols (parse and push right-to-left - leftmost ends up on top)
            push_symbols = trans['push']
            if push_symbols != 'λ':
                # Parse the push string into individual stack symbols
                symbols_to_push = parse_stack_symbols(push_symbols, A.stack_alphabet)
                # Push symbols right-to-left (leftmost symbol ends up on top of stack)
                # E.g., "TE'" means push E' first, then T, so T ends up on top
                for symbol in reversed(symbols_to_push):
                    new_stack.append(symbol)

            # Update input position
            new_input_pos = config.input_pos
            if trans['input'] != 'λ':
                new_input_pos += 1

            # Create transition description
            input_display = trans['input'] if trans['input'] != 'λ' else 'λ'
            transition_desc = (
                f"{config.state} --[{input_display}, {trans['pop']}/{trans['push']}]--> {new_state}"
            )

            new_config = Configuration(
                state=new_state,
                input_pos=new_input_pos,
                stack=new_stack,
                path=config.path + [transition_desc]
            )

            queue.append(new_config)

    return "reject"


def format_accept(path: List[str], input_string: str) -> str:
    """
    Format the acceptance result with the path.

    Args:
        path: List of transition descriptions
        input_string: The accepted input string

    Returns:
        Formatted acceptance string
    """
    result = "accept\n"
    result += f"\nInput: '{input_string}'\n"
    result += f"Accepting path ({len(path)} transitions):\n"
    for i, transition in enumerate(path, 1):
        result += f"  {i}. {transition}\n"
    return result


def main():
    """Main function for command-line usage"""
    if len(sys.argv) < 2:
        print("Usage: python accept.py <input_string> [--pda automaton_file]")
        print("\nExamples:")
        print("  python accept.py '2+3'              # Use grammar-based parser")
        print("  python accept.py '(5*2)+3'          # Use grammar-based parser")
        print("  python accept.py '2+3' --pda ../automaton/automaton.txt  # Use PDA")
        sys.exit(1)

    input_string = sys.argv[1]

    # Check if PDA mode is requested
    use_pda = '--pda' in sys.argv
    automaton_file = None
    if use_pda:
        pda_index = sys.argv.index('--pda')
        if pda_index + 1 < len(sys.argv):
            automaton_file = sys.argv[pda_index + 1]
        else:
            automaton_file = '../automaton/automaton.txt'

    try:
        print(f"Testing string: '{input_string}'")
        print("-" * 60)

        if use_pda and automaton_file:
            # PDA-based acceptance
            print(f"Mode: PDA Simulator")
            print(f"Loading automaton from: {automaton_file}")
            pda = load_automaton(automaton_file)
            print(f"Loaded PDA with {len(pda.states)} states and {len(pda.transitions)} transitions\n")
            result = accept(pda, input_string)
        else:
            # Grammar-based acceptance (default)
            print(f"Mode: Grammar-based LL(1) Parser\n")
            result = accept_grammar(input_string)

        print(result)

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
