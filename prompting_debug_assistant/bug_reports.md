# Structured Bug Reports

This document provides formal debugging reports for all five fixed snippets, detailing the file name, bug summary, root cause, resolution (AI suggestion and manual edits), and lessons learned.

---

## Bug Report – `bug1.py`
- **File Name**: `bug_snippets/bug1.py` (fixed in `bug_fixes/bug1_fixed.py`)
- **Summary**: Syntax errors prevented the script from executing.
- **Root Cause**: The function definition `def calculate_average(numbers)` was missing a trailing colon (`:`), and the `print("Average:", calculate_average(scores)` call was missing a closing parenthesis (`)`).
- **Resolution**: Add a colon at the end of the `def` line and close the parenthesis on the `print` call (AI suggestion; no manual edits needed).
- **Lessons Learned**: Always verify syntax delimiters (colons, parentheses, brackets) and run the interpreter early to catch errors immediately.

---

## Bug Report – `bug2.js`
- **File Name**: `bug_snippets/bug2.js` (fixed in `bug_fixes/bug2_fixed.js`)
- **Summary**: Logical error in discount calculation caused the final price to increase instead of decrease.
- **Root Cause**: The formula used `price + discountAmount` instead of subtracting the discount amount from the original price.
- **Resolution**: Replace `+` with `-` so the line reads `const finalPrice = price - discountAmount;` (AI suggestion; no manual edits needed).
- **Lessons Learned**: Code that runs without crashing can still produce wrong results; always validate output against expected business logic with concrete test cases.

---

## Bug Report – `bug3.py`
- **File Name**: `bug_snippets/bug3.py` (fixed in `bug_fixes/bug3_fixed.py`)
- **Summary**: Unhandled runtime exceptions (`ZeroDivisionError` and `KeyError`) crashed the script on edge-case inputs.
- **Root Cause**: Direct indexing `users[user_id]` crashed for missing user `"u3"`, and dividing `completed / total` crashed when `total_tasks` was `0` for user `"u2"`.
- **Resolution**: Replaced direct lookup with `users.get(user_id)` and checked `total == 0` before dividing (AI suggestion). Manually added explicit `if user is None: return 0` and `.get(..., 0)` defaults so every edge case returns `0`.
- **Lessons Learned**: Always validate dictionary keys and denominators before performing lookups or division.

---

## Bug Report – `bug4.c`
- **File Name**: `bug_snippets/bug4.c` (fixed in `bug_fixes/bug4_fixed.c`)
- **Summary**: Off-by-one error in loop condition caused out-of-bounds array access.
- **Root Cause**: The loop condition `i <= size` read one element past the valid indices (`0` to `size - 1`), accessing `arr[5]` in a 5-element array and causing undefined behavior.
- **Resolution**: Changed the loop condition from `i <= size` to `i < size` (AI suggestion; no manual edits needed). Verified clean compilation with `gcc -Wall -Wextra -Werror`.
- **Lessons Learned**: In zero-indexed languages like C, always use strict `<` bounds against array length and compile with warning flags enabled.

---

## Bug Report – `bug5.js`
- **File Name**: `bug_snippets/bug5.js` (fixed in `bug_fixes/bug5_fixed.js`)
- **Summary**: Misuse of `Math.max()` and `Math.min()` returned `NaN` for highest and lowest temperatures.
- **Root Cause**: Both methods expect separate numeric arguments rather than a single array object, so passing `temps` directly failed.
- **Resolution**: Used spread syntax (`...temps`) in `Math.max(...temps)` and `Math.min(...temps)` (AI suggestion; no manual edits needed).
- **Lessons Learned**: Check the exact parameter signature of built-in library methods before passing arrays or collections directly.