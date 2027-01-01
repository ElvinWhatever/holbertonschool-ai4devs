# Fix Validation Report

This document validates that each fixed code file in `bug_fixes/` executes without errors and passes both standard and edge-case tests.

---

## Bug 1 – `bug1_fixed.py`
- **File**: `bug_fixes/bug1_fixed.py`
- **Test Command**: `python3 bug_fixes/bug1_fixed.py`
- **Test Cases**:
  1. Standard case — **Input**: `scores = [80, 90, 75, 100]` | **Expected Output**: `Average: 86.25` | **Actual Output**: `Average: 86.25` ✅
  2. Edge case — **Input**: `[]` (empty list) | **Expected Output**: `0` | **Actual Output**: `0` ✅
- **Manual Tweaks**: None required beyond the AI-suggested fix.
- **Status**: PASS ✅

## Bug 2 – `bug2_fixed.js`
- **File**: `bug_fixes/bug2_fixed.js`
- **Test Command**: `node bug_fixes/bug2_fixed.js`
- **Test Cases**:
  1. Standard case — **Input**: `originalPrice = 120, discount = 25` | **Expected Output**: `Final price: 90` | **Actual Output**: `Final price: 90` ✅
  2. Edge case — **Input**: `price = -10, discountPercent = 20` | **Expected Output**: `0` | **Actual Output**: `0` ✅
- **Manual Tweaks**: None required beyond the AI-suggested fix.
- **Status**: PASS ✅

## Bug 3 – `bug3_fixed.py`
- **File**: `bug_fixes/bug3_fixed.py`
- **Test Command**: `python3 bug_fixes/bug3_fixed.py`
- **Test Cases**:
  1. Standard case — **Input**: `user_id = "u1"` (`completed_tasks = 5, total_tasks = 10`) | **Expected Output**: `50.0` | **Actual Output**: `50.0` ✅
  2. Edge case (zero division) — **Input**: `user_id = "u2"` (`completed_tasks = 0, total_tasks = 0`) | **Expected Output**: `0` | **Actual Output**: `0` ✅
  3. Edge case (missing key) — **Input**: `user_id = "u3"` (not in `users`) | **Expected Output**: `0` | **Actual Output**: `0` ✅
- **Manual Tweaks**: Added explicit `users.get(user_id)` and `total == 0` checks to return `0` safely.
- **Status**: PASS ✅

## Bug 4 – `bug4_fixed.c`
- **File**: `bug_fixes/bug4_fixed.c`
- **Test Command**: `gcc -Wall -Wextra -Werror bug_fixes/bug4_fixed.c -o bug4_fixed && ./bug4_fixed`
- **Test Cases**:
  1. Standard case — **Input**: `numbers = {12, 45, 7, 89, 23}, size = 5` | **Expected Output**: `Max value: 89` | **Actual Output**: `Max value: 89` ✅
  2. Compilation check — Compiled with `-Wall -Wextra -Werror` with zero warnings and no out-of-bounds access. ✅
- **Manual Tweaks**: None required beyond the AI-suggested fix (`i < size`).
- **Status**: PASS ✅

## Bug 5 – `bug5_fixed.js`
- **File**: `bug_fixes/bug5_fixed.js`
- **Test Command**: `node bug_fixes/bug5_fixed.js`
- **Test Cases**:
  1. Standard case — **Input**: `weeklyTemps = [18, 21, 19, 24, 22]` | **Expected Output**: `{ highest: 24, lowest: 18, average: 20.8 }` | **Actual Output**: `{ highest: 24, lowest: 18, average: 20.8 }` ✅
- **Manual Tweaks**: None required beyond the AI-suggested spread syntax (`...temps`).
- **Status**: PASS ✅
