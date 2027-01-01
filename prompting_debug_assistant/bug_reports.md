# Structured Bug Reports

This document provides formal debugging reports for all five fixed snippets, detailing the root cause, AI-suggested and manual resolutions, before/after code comparisons, and key lessons learned.

---

## Bug Report – `bug1.py`
- **File Name**: `bug_snippets/bug1.py` (fixed in `bug_fixes/bug1_fixed.py`)
- **Summary**: Syntax errors prevented the script from executing.
- **Root Cause**: The function definition `def calculate_average(numbers)` was missing a trailing colon (`:`), and the `print("Average:", calculate_average(scores)` statement was missing a closing parenthesis (`)`).
- **Resolution**:
  - *AI Suggestion*: Add `:` at the end of the `def` line and close the parenthesis on the `print` call.
  - *Manual Edits*: None required.
- **Before / After**:
  ```python
  # Before
  def calculate_average(numbers)
  ...
  print("Average:", calculate_average(scores)

  # After
  def calculate_average(numbers):
  ...
  print("Average:", calculate_average(scores))