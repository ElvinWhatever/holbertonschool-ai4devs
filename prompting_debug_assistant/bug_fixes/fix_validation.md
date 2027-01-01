## Bug 1 – bug1_fixed.py
**Input**: `scores = [80, 90, 75, 100]`
**Expected Output**: `Average: 86.25`
**Actual Output**: `Average: 86.25` ✅
**Notes**: Also tested with an empty list `[]`, which safely returned `0`. No manual tweaks needed beyond AI suggestion.

## Bug 2 – bug2_fixed.js
**Input**: `originalPrice = 120, discount = 25`
**Expected Output**: `Final price: 90`
**Actual Output**: `Final price: 90` ✅
**Notes**: Tested with negative values (`-10, 20`) and confirmed it returns `0`. Fix applied directly as suggested by AI.

## Bug 3 – bug3_fixed.py
**Input**: `data` with user IDs `"u1"`, `"u2"`, and missing `"u3"`
**Expected Output**:
- `"u1"`: `50.0`
- `"u2"`: `0`
- `"u3"`: `0`
**Actual Output**:
- `"u1"`: `50.0`
- `"u2"`: `0`
- `"u3"`: `0` ✅
**Notes**: Using `users.get(user_id)` and checking `total == 0` prevented both `KeyError` and `ZeroDivisionError`.

## Bug 4 – bug4_fixed.c
**Input**: `numbers = {12, 45, 7, 89, 23}, size = 5`
**Expected Output**: `Max value: 89`
**Actual Output**: `Max value: 89` ✅
**Notes**: Compiled cleanly with `gcc -Wall -Wextra -Werror bug4_fixed.c -o bug4_fixed` with no warnings or out-of-bounds memory access.

## Bug 5 – bug5_fixed.js
**Input**: `weeklyTemps = [18, 21, 19, 24, 22]`
**Expected Output**: `{ highest: 24, lowest: 18, average: 20.8 }`
**Actual Output**: `{ highest: 24, lowest: 18, average: 20.8 }` ✅
**Notes**: Spreading `...temps` into `Math.max` and `Math.min` resolved the `NaN` issue cleanly.
