"""
Reverse a String - Multiple Approaches
======================================

This module provides several clean, idiomatic ways to reverse a string in
Python, along with time/space complexity analysis for each.

Approaches:
    1. Slicing            - reverse_string_slice        (most Pythonic)
    2. Built-in reversed  - reverse_string_reversed     (iterator + join)
    3. Two-pointer swap   - reverse_string_two_pointer  (in-place list swap)
    4. Recursive          - reverse_string_recursive    (educational)
    5. Loop / join        - reverse_string_loop         (manual accumulation)

All functions accept a string and return the reversed string.
"""

from typing import List


def reverse_string_slice(s: str) -> str:
    """
    Reverse a string using Python's extended slice syntax.

    Time  : O(n) - slicing creates a new string of length n.
    Space : O(n) - the reversed copy.

    This is the most Pythonic and recommended approach.
    """
    return s[::-1]


def reverse_string_reversed(s: str) -> str:
    """
    Reverse a string using the built-in reversed() iterator.

    Time  : O(n) - iterates over the string once.
    Space : O(n) - the joined result.

    reversed() returns an iterator over the characters in reverse order,
    and ''.join() concatenates them into a new string.
    """
    return ''.join(reversed(s))


def reverse_string_two_pointer(s: str) -> str:
    """
    Reverse a string using the two-pointer technique on a list of chars.

    Time  : O(n) - each character is swapped at most once.
    Space : O(n) - the list copy of the string.

    Demonstrates the classic in-place swap algorithm. Strings are immutable
    in Python, so we convert to a list first, swap from both ends toward
    the middle, then join back into a string.
    """
    chars: List[str] = list(s)
    left, right = 0, len(chars) - 1

    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1

    return ''.join(chars)


def reverse_string_recursive(s: str) -> str:
    """
    Reverse a string recursively.

    Time  : O(n^2) - string concatenation in each recursive call is O(n),
            and there are n calls, giving O(n^2) in the worst case.
    Space : O(n)   - recursion stack depth is n.

    Educational only; not recommended for large strings due to recursion
    depth limits and quadratic time.
    """
    if len(s) <= 1:
        return s
    return reverse_string_recursive(s[1:]) + s[0]


def reverse_string_loop(s: str) -> str:
    """
    Reverse a string by iterating and prepending each character.

    Time  : O(n^2) - string concatenation in a loop is O(n) per step.
    Space : O(n)   - the accumulated result.

    Educational only; prefer slicing or reversed() for real code.
    """
    result = ""
    for ch in s:
        result = ch + result
    return result


if __name__ == "__main__":
    test_cases = [
        "hello",
        "Python",
        "racecar",
        "a",
        "",
        "The quick brown fox jumps over the lazy dog",
    ]

    approaches = {
        "slice": reverse_string_slice,
        "reversed": reverse_string_reversed,
        "two_pointer": reverse_string_two_pointer,
        "recursive": reverse_string_recursive,
        "loop": reverse_string_loop,
    }

    all_passed = True
    for s in test_cases:
        expected = s[::-1]
        for name, func in approaches.items():
            got = func(s)
            status = "PASS" if got == expected else "FAIL"
            if got != expected:
                all_passed = False
            print(f"[{status}] {name:12s} reverse({s!r}) = {got!r}")

    print("\nAll tests passed!" if all_passed else "\nSome tests FAILED.")
