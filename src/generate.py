#!/usr/bin/env python3
"""
EECS 510 - Theory of Computing
Final Project - Random String Generator

Generates random strings according to the arithmetic expression grammar.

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

import random
import sys
from typing import List, Optional


# =============================================================================
# Grammar Definition (same as accept.py)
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
# String Generator
# =============================================================================

class StringGenerator:
    """Generates random strings from the grammar"""

    def __init__(self, max_depth: int = 10, parenthesis_prob: float = 0.3,
                 operator_prob: float = 0.5):
        """
        Initialize generator with control parameters.

        Args:
            max_depth: Maximum recursion depth (controls expression complexity)
            parenthesis_prob: Probability of choosing parenthesized expression in F
            operator_prob: Probability of continuing with an operator in E'/T'
        """
        self.max_depth = max_depth
        self.parenthesis_prob = parenthesis_prob
        self.operator_prob = operator_prob
        self.derivation: List[str] = []

    def generate(self, show_derivation: bool = False) -> str:
        """Generate a random valid string from the grammar"""
        self.derivation = []
        result = self._expand('E', depth=0)
        if show_derivation:
            return result, self.derivation
        return result

    def _expand(self, symbol: str, depth: int) -> str:
        """Expand a grammar symbol into a string"""
        # Terminal symbol - return as is
        if symbol in TERMINALS:
            return symbol
        if symbol == 'λ':
            return ''

        # Non-terminal symbol - choose a production
        productions = GRAMMAR.get(symbol, [])
        if not productions:
            return ''

        # Choose production based on symbol and depth
        production = self._choose_production(symbol, productions, depth)
        self.derivation.append(f"{symbol} → {' '.join(production)}")

        # Expand each symbol in the production
        result = ''
        for s in production:
            result += self._expand(s, depth + 1)
        return result

    def _choose_production(self, symbol: str, productions: List[List[str]],
                          depth: int) -> List[str]:
        """Choose a production rule with controlled randomness"""

        # E and T have only one production
        if symbol in ['E', 'T']:
            return productions[0]

        # D: choose a random digit
        if symbol == 'D':
            return random.choice(productions)

        # E' and T': decide whether to add operator or use epsilon
        if symbol in ["E'", "T'"]:
            # Reduce operator probability as depth increases
            adjusted_prob = self.operator_prob * (1 - depth / (self.max_depth * 2))
            if depth >= self.max_depth or random.random() > adjusted_prob:
                return ['λ']  # Stop adding operators
            # Choose + or - for E', * or / for T'
            return random.choice(productions[:-1])  # Exclude epsilon

        # F: choose between (E) and D
        if symbol == 'F':
            # Reduce parenthesis probability as depth increases
            adjusted_prob = self.parenthesis_prob * (1 - depth / self.max_depth)
            if depth >= self.max_depth or random.random() > adjusted_prob:
                return ['D']  # Choose digit
            return ['(', 'E', ')']  # Choose parenthesized expression

        return random.choice(productions)


def generate_string(max_depth: int = 10, parenthesis_prob: float = 0.3,
                   operator_prob: float = 0.5) -> str:
    """
    Generate a single random valid string.

    Args:
        max_depth: Maximum recursion depth
        parenthesis_prob: Probability of parenthesized expressions (0.0-1.0)
        operator_prob: Probability of adding operators (0.0-1.0)

    Returns:
        A valid arithmetic expression string
    """
    gen = StringGenerator(max_depth, parenthesis_prob, operator_prob)
    return gen.generate()


def generate_strings(count: int, max_depth: int = 10,
                    parenthesis_prob: float = 0.3,
                    operator_prob: float = 0.5) -> List[str]:
    """Generate multiple random strings"""
    return [generate_string(max_depth, parenthesis_prob, operator_prob)
            for _ in range(count)]


def main():
    """Main function for command-line usage"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Generate random arithmetic expressions from the grammar'
    )
    parser.add_argument('-n', '--count', type=int, default=10,
                       help='Number of strings to generate (default: 10)')
    parser.add_argument('-d', '--depth', type=int, default=5,
                       help='Maximum recursion depth (default: 5)')
    parser.add_argument('-p', '--paren-prob', type=float, default=0.3,
                       help='Probability of parentheses (default: 0.3)')
    parser.add_argument('-o', '--op-prob', type=float, default=0.5,
                       help='Probability of adding operators (default: 0.5)')
    parser.add_argument('--derivation', action='store_true',
                       help='Show derivation for each string') 
    parser.add_argument('--seed', type=int, default=None,
                       help='Random seed for reproducibility')

    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    print("=" * 60)
    print("Random Arithmetic Expression Generator")
    print("=" * 60)
    print(f"Generating {args.count} strings...")
    print(f"Parameters: depth={args.depth}, paren_prob={args.paren_prob}, op_prob={args.op_prob}")
    print("-" * 60)

    for i in range(args.count):
        gen = StringGenerator(args.depth, args.paren_prob, args.op_prob)

        if args.derivation:
            result, derivation = gen.generate(show_derivation=True)
            print(f"\n{i+1}. '{result}'")
            print("   Derivation:")
            for step in derivation:
                print(f"      {step}")
        else:
            result = gen.generate()
            print(f"{i+1}. {result}")

    print("-" * 60)


if __name__ == "__main__":
    main()
