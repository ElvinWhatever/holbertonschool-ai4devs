## Bug 1 – bug1.py
**AI Diagnosis**: Python raises a `SyntaxError` because the function definition `def calculate_average(numbers)` is missing a colon (`:`) at the end of the line, and the final `print("Average:", calculate_average(scores)` call is missing its closing parenthesis `)`.
**Suggested Fix**: Add a colon at the end of `def calculate_average(numbers):` and close the parenthesis on `print("Average:", calculate_average(scores))`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. Running `python3 bug1.py` outputs `Average: 86.25`.

## Bug 2 – bug2.js
**AI Diagnosis**: There is a logical error in `applyDiscount`. The line `const finalPrice = price + discountAmount;` adds the discount amount to the original price instead of subtracting it, increasing the price from `120` to `150`.
**Suggested Fix**: Change the `+` operator to `-` so it reads `const finalPrice = price - discountAmount;`.
**Alternative Fixes Tested**: Also considered `const finalPrice = price * (1 - discountPercent / 100);` — both produce the same result (`90`).
**Result**: Fix works as expected. Running `node bug2.js` outputs `Final price: 90`.

## Bug 3 – bug3.py
**AI Diagnosis**: Calling `get_user_score_ratio(data, "u2")` raises a `ZeroDivisionError` because `total_tasks` is `0`. Calling `get_user_score_ratio(data, "u3")` raises a `KeyError` because `"u3"` does not exist in the `users` dictionary.
**Suggested Fix**: Check if `user_id` exists in `users` using `users.get(user_id)` and return `0` (or `None`) if missing. Also check if `total == 0` before dividing to prevent `ZeroDivisionError`.
**Alternative Fixes Tested**: Wrapped the lookup and division in a `try...except (KeyError, ZeroDivisionError)` block. Both approaches prevent crashes, though explicit `if` checks make the return value clearer.
**Result**: Fix works as expected. Both edge cases (`"u2"` and `"u3"`) are handled cleanly without runtime exceptions.

## Bug 4 – bug4.c
**AI Diagnosis**: There is an off-by-one error in the `for` loop condition `i <= size`. Since C arrays are zero-indexed, valid indices for a 5-element array are `0` through `4`. Accessing `arr[5]` reads out of bounds and causes undefined behavior.
**Suggested Fix**: Change the loop condition from `i <= size` to `i < size`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. Compiling with `gcc -Wall -Wextra -Werror bug4.c` and running outputs `Max value: 89`.

## Bug 5 – bug5.js
**AI Diagnosis**: `Math.max(temps)` and `Math.min(temps)` return `NaN` because both methods expect separate numeric arguments rather than a single array object.
**Suggested Fix**: Use the spread syntax (`...temps`) so the calls become `Math.max(...temps)` and `Math.min(...temps)`.
**Alternative Fixes Tested**: Tested `temps.reduce((a, b) => Math.max(a, b))` and `temps.reduce((a, b) => Math.min(a, b))`, which also work and are safer for very large arrays, but spread syntax is cleaner for this dataset.
**Result**: Fix works as expected. Running `node bug5.js` outputs `{ highest: 24, lowest: 18, average: 20.8 }`.
