# Python String Reverse

A clean, well-documented Python module that reverses a string using five
different approaches, each with time/space complexity analysis.

## Usage

```python
from reverse_string import reverse_string_slice

print(reverse_string_slice("hello"))  # "olleh"
```

## Approaches

| Function                    | Time   | Space | Notes                          |
|-----------------------------|--------|-------|--------------------------------|
| `reverse_string_slice`      | O(n)   | O(n)  | Most Pythonic — `s[::-1]`      |
| `reverse_string_reversed`   | O(n)   | O(n)  | `''.join(reversed(s))`         |
| `reverse_string_two_pointer`| O(n)   | O(n)  | In-place swap on a char list   |
| `reverse_string_recursive`  | O(n²)  | O(n)  | Educational only               |
| `reverse_string_loop`       | O(n²)  | O(n)  | Educational only               |

## Run Tests

```bash
python reverse_string.py
```

The module includes a `__main__` block that runs a set of test cases
(including empty string, single char, and palindrome) against every
approach and reports pass/fail.
