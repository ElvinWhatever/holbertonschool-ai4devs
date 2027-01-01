# Reflection on AI-Assisted Debugging

## Introduction
In this task, I built a small collection of five buggy code snippets across Python, JavaScript, and C (`bug1.py` through `bug5.js`), covering syntax errors, logical errors, runtime exceptions, off-by-one loop logic, and library misuse. I used an AI assistant to diagnose each bug, tested its proposed fixes, and documented the full process in structured logs and reports. The goal was to evaluate how effectively AI speeds up debugging while identifying where human judgment remains essential.

## AI Strengths
The AI performed exceptionally well on well-defined, pattern-based defects. The easiest bugs for it to solve were the syntax error in `bug1.py` (missing colon and closing parenthesis), the off-by-one loop bound in `bug4.c` (`i <= size` instead of `i < size`), and the library misuse in `bug5.js` (`Math.max(temps)` returning `NaN`). In each case, the AI pinpointed the exact line, explained the root cause clearly, and provided a clean one-line fix—such as replacing `Math.max(temps)` with `Math.max(...temps)`—that worked on the very first run. Even for the logical error in `bug2.js`, the AI immediately recognized that adding `discountAmount` contradicted the function name `applyDiscount` and offered both subtraction and multiplication alternatives.

## AI Weaknesses
The hardest case for the AI to handle cleanly without ambiguity was `bug3.py`, which involved runtime exceptions (`ZeroDivisionError` and `KeyError`). While the AI accurately identified both failure points, its initial explanation offered multiple design choices—returning `0`, returning `None`, or raising a custom message via `try...except`—without knowing how the rest of an application would expect that edge case to behave. Overall, my trust level in the AI is high for syntactic and mechanical bugs, moderate for library usage, and cautious for edge-case or domain-specific behavior. I never apply an AI-generated fix blindly without compiling or running tests against it first.

## Human Role
Human intuition and verification were critical in deciding the right contract for `bug3.py`. I manually adjusted the fix to use `users.get(user_id)` alongside `.get(..., 0)` defaults and an explicit `if user is None: return 0` check so that every invalid or zero-task case returned a consistent numeric value. Human judgment was also required when testing `bug4.c` with strict compiler flags (`gcc -Wall -Wextra -Werror`) and verifying that the fixed scripts matched their intended outputs for both normal and boundary inputs.

## Conclusion
Overall, AI-assisted debugging made the workflow noticeably faster, especially for catching typos, bounds errors, and API signature mistakes in seconds. However, AI works best as a fast collaborator rather than an autonomous replacement. Developers still own the responsibility of defining intended behavior, choosing sensible edge-case handling, and validating every fix through real tests.