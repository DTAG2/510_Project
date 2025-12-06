#!/usr/bin/env python3
"""
EECS 510 - Theory of Computing
Final Project - Part 5: Test Cases

Comprehensive test cases for the Arithmetic Expression Language PDA.
Includes valid and invalid strings with explanations.

Author: Daniel Gonzales and Sina Asheghalishahi
Date: November 2025
"""

from accept import load_automaton, accept
import os


# Test cases: (input_string, expected_result, description)
VALID_STRINGS = [
    ("5", "accept", "Single digit - simplest valid expression"),
    ("0", "accept", "Zero is a valid digit"),
    ("9", "accept", "Largest single digit"),
    ("2+3", "accept", "Simple addition"),
    ("7-4", "accept", "Simple subtraction"),
    ("6*8", "accept", "Simple multiplication"),
    ("9/3", "accept", "Simple division"),
    ("(5)", "accept", "Parenthesized single digit"),
    ("(2+3)", "accept", "Parenthesized addition"),
    ("2+3*4", "accept", "Mixed operators with precedence"),
    ("(2+3)*4", "accept", "Parentheses override precedence"),
    ("((5))", "accept", "Nested parentheses around digit"),
    ("(2+3)*(4+5)", "accept", "Two parenthetical expressions"),
    ("1+2+3", "accept", "Multiple additions"),
    ("8/(2+2)", "accept", "Division with parenthetical divisor"),
    ("((3+5)*2)/4", "accept", "Deeply nested expression"),
    ("9-3-2", "accept", "Chained subtraction"),
    ("1*2*3*4", "accept", "Multiple multiplications"),
    ("(((9)))", "accept", "Very deeply nested single digit"),
    ("5+6-7", "accept", "Mixed addition and subtraction"),
]

INVALID_STRINGS = [
    ("", "reject", "Empty string"),
    ("+5", "reject", "Operator at beginning"),
    ("5+", "reject", "Operator at end"),
    ("2++3", "reject", "Consecutive operators"),
    ("*5", "reject", "Multiplication at beginning"),
    ("5/", "reject", "Division at end"),
    ("(2+)", "reject", "Incomplete expression in parentheses"),
    ("(2+3", "reject", "Unmatched opening parenthesis"),
    ("2+3)", "reject", "Unmatched closing parenthesis"),
    (")(3+2", "reject", "Parentheses in wrong order"),
    ("((2+3)", "reject", "Missing closing parenthesis"),
    ("2+3)*4", "reject", "Extra closing parenthesis"),
    ("(", "reject", "Standalone opening parenthesis"),
    (")", "reject", "Standalone closing parenthesis"),
    ("2+-3", "reject", "Consecutive operators (operator as operand)"),
    ("5 * 5", "reject", "Contains spaces (not in alphabet)"),
    ("2 + 3", "reject", "Spaces between tokens"),
    ("12+3", "reject", "Multi-digit number (treated as 1, 2, +, 3)"),
    ("3.5+2", "reject", "Decimal point not in alphabet"),
    ("a+b", "reject", "Letters not in alphabet"),
]


def run_test_suite():
    """Run all test cases and report results"""
    # Get the automaton file path
    script_dir = os.path.dirname(os.path.abspath(__file__))
    automaton_path = os.path.join(script_dir, '..', 'automaton', 'automaton.txt')

    try:
        # Load the automaton
        print("=" * 70)
        print("EECS 510 - Arithmetic Expression PDA Test Suite")
        print("=" * 70)
        print(f"\nLoading automaton from: {automaton_path}")
        pda = load_automaton(automaton_path)
        print(f"Loaded PDA: {len(pda.states)} states, {len(pda.transitions)} transitions")
        print()

        # Test valid strings
        print("=" * 70)
        print("TESTING VALID STRINGS (Expected to Accept)")
        print("=" * 70)
        valid_passed = 0
        valid_failed = 0

        for i, (test_string, expected, description) in enumerate(VALID_STRINGS, 1):
            result = accept(pda, test_string)
            is_accepted = result.startswith("accept")
            status = "✓ PASS" if is_accepted else "✗ FAIL"

            if is_accepted:
                valid_passed += 1
            else:
                valid_failed += 1

            print(f"\nTest {i}: {status}")
            print(f"  Input: '{test_string}'")
            print(f"  Description: {description}")
            print(f"  Expected: {expected}, Got: {'accept' if is_accepted else 'reject'}")

            if not is_accepted:
                print(f"  ERROR: Expected acceptance but got rejection!")

        # Test invalid strings
        print("\n" + "=" * 70)
        print("TESTING INVALID STRINGS (Expected to Reject)")
        print("=" * 70)
        invalid_passed = 0
        invalid_failed = 0

        for i, (test_string, expected, description) in enumerate(INVALID_STRINGS, 1):
            result = accept(pda, test_string)
            is_rejected = result == "reject"
            status = "✓ PASS" if is_rejected else "✗ FAIL"

            if is_rejected:
                invalid_passed += 1
            else:
                invalid_failed += 1

            print(f"\nTest {i}: {status}")
            print(f"  Input: '{test_string}'")
            print(f"  Description: {description}")
            print(f"  Expected: {expected}, Got: {'reject' if is_rejected else 'accept'}")

            if not is_rejected:
                print(f"  ERROR: Expected rejection but got acceptance!")
                print(f"  Result: {result[:100]}...")  # Show first 100 chars

        # Summary
        print("\n" + "=" * 70)
        print("TEST SUMMARY")
        print("=" * 70)
        total_tests = len(VALID_STRINGS) + len(INVALID_STRINGS)
        total_passed = valid_passed + invalid_passed
        total_failed = valid_failed + invalid_failed

        print(f"\nValid Strings:   {valid_passed}/{len(VALID_STRINGS)} passed")
        print(f"Invalid Strings: {invalid_passed}/{len(INVALID_STRINGS)} passed")
        print(f"\nTotal:           {total_passed}/{total_tests} passed ({100*total_passed/total_tests:.1f}%)")

        if total_failed == 0:
            print("\n🎉 ALL TESTS PASSED! 🎉")
            return 0
        else:
            print(f"\n⚠️  {total_failed} TEST(S) FAILED")
            return 1

    except FileNotFoundError as e:
        print(f"Error: {e}")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


def demonstrate_acceptance():
    """Demonstrate acceptance with detailed paths for a few examples"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    automaton_path = os.path.join(script_dir, '..', 'automaton', 'automaton.txt')

    print("=" * 70)
    print("DEMONSTRATION: Detailed Acceptance Paths")
    print("=" * 70)

    try:
        pda = load_automaton(automaton_path)

        demo_strings = [
            ("5", "Single digit"),
            ("2+3", "Simple addition"),
            ("(2+3)*4", "Parentheses with operator"),
        ]

        for test_string, description in demo_strings:
            print(f"\n{'=' * 70}")
            print(f"Example: {description}")
            print(f"{'=' * 70}")
            result = accept(pda, test_string)
            print(result)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    """Run test suite when executed directly"""
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demonstrate_acceptance()
    else:
        exit_code = run_test_suite()
        sys.exit(exit_code)
