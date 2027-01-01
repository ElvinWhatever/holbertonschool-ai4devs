## Bug 1 – bug1.py
**Intended Behavior**:
The script defines a function `calculate_average(numbers)` that accepts a list of numeric values and computes their arithmetic mean. It should iterate through all elements in the list to accumulate their sum, check whether the list is empty (returning `0` to avoid division by zero), and otherwise divide the total sum by the count of elements. At the script level, it initializes a sample list of scores (`[80, 90, 75, 100]`), invokes `calculate_average`, and prints the resulting average value to the console.
**Issue Type**: Syntax error.
**Notes**: Missing colon (`:`) at the end of the `def calculate_average(numbers)` function signature and a missing closing parenthesis on the `print(...)` call.

## Bug 2 – bug2.js
**Intended Behavior**:
The script defines a function `applyDiscount(price, discountPercent)` that calculates the final sale price of an item after applying a percentage discount. If either `price` or `discountPercent` is negative, the function should safely return `0`. Otherwise, it computes the discount amount as a percentage of the original price, subtracts that amount from the original price, and returns the reduced final price. The script tests this behavior with `originalPrice = 120` and `discount = 25`, expecting the output `Final price: 90`.
**Issue Type**: Logical error.
**Notes**: The function adds `discountAmount` to `price` instead of subtracting it, resulting in a price increase (`150`) instead of a discount (`90`).

## Bug 3 – bug3.py
**Intended Behavior**:
The script defines a function `get_user_score_ratio(users, user_id)` that looks up a user record in a dictionary by `user_id` and calculates their task completion percentage. It should read `completed_tasks` and `total_tasks` for the given user, compute the ratio of completed to total tasks, convert it to a percentage, and return the value rounded to two decimal places. If the user ID does not exist or `total_tasks` is `0`, the function should handle those edge cases gracefully (for example, returning `0` or an appropriate message) instead of crashing.
**Issue Type**: Runtime exceptions (`ZeroDivisionError` and `KeyError`).
**Notes**: Calling the function for `"u2"` triggers a `ZeroDivisionError` because `total_tasks` is `0`, and calling it for `"u3"` triggers a `KeyError` because `"u3"` is missing from the `users` dictionary.

## Bug 4 – bug4.c
**Intended Behavior**:
The program defines a function `find_max(int arr[], int size)` that takes an integer array and its length, initializes `max` with the first element, and iterates through the remaining valid indices (`1` through `size - 1`). During each iteration, it compares the current element against `max` and updates `max` if a larger value is found, finally returning the maximum integer. In `main`, it initializes a 5-element array `{12, 45, 7, 89, 23}`, calls `find_max`, and prints `Max value: 89`.
**Issue Type**: Off-by-one error / loop logic issue.
**Notes**: The loop condition `i <= size` reads one element past the end of the array (`arr[5]`), causing undefined behavior instead of stopping at `i < size`.

## Bug 5 – bug5.js
**Intended Behavior**:
The script defines a function `getTemperatureStats(temps)` that accepts an array of numeric temperature readings and returns a summary object containing three statistics: `highest` (the maximum temperature), `lowest` (the minimum temperature), and `average` (the arithmetic mean calculated by summing all elements with `reduce` and dividing by `temps.length`). At the bottom, it passes a weekly temperature array (`[18, 21, 19, 24, 22]`) and logs `{ highest: 24, lowest: 18, average: 20.8 }`.
**Issue Type**: Misuse of data types or libraries.
**Notes**: `Math.max()` and `Math.min()` expect separate numeric arguments rather than an array; passing `temps` directly without spreading (`...temps`) returns `NaN` for both `highest` and `lowest`.
