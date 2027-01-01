## Bug 1 – bug1.py
**Intended Behavior**: Calculate and return the arithmetic mean of a list of numbers, returning 0 if the list is empty.
**Issue Type**: Syntax error.
**Notes**: Missing colon (`:`) at the end of the `def calculate_average(numbers)` line and a missing closing parenthesis on the `print(...)` call.

## Bug 2 – bug2.js
**Intended Behavior**: Calculate the final price of an item after applying a percentage discount.
**Issue Type**: Logical error.
**Notes**: The function adds `discountAmount` to `price` instead of subtracting it, resulting in a price increase instead of a discount.

## Bug 3 – bug3.py
**Intended Behavior**: Look up a user by ID and return their task completion percentage rounded to two decimal places.
**Issue Type**: Runtime exceptions (`ZeroDivisionError` and `KeyError`).
**Notes**: Calling the function for `"u2"` divides by zero because `total_tasks` is `0`, and calling it for `"u3"` raises a `KeyError` because the ID does not exist in `users`.

## Bug 4 – bug4.c
**Intended Behavior**: Find and return the largest integer in an array of a given size.
**Issue Type**: Off-by-one error / loop logic issue.
**Notes**: The loop condition `i <= size` reads one element past the end of the array (`arr[5]`), causing undefined behavior instead of stopping at `i < size`.

## Bug 5 – bug5.js
**Intended Behavior**: Return the highest, lowest, and average temperatures from an array of numbers.
**Issue Type**: Misuse of data types or libraries.
**Notes**: `Math.max()` and `Math.min()` expect separate numeric arguments, not an array; passing `temps` directly without spreading (`...temps`) returns `NaN`.
