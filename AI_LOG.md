# AI Usage Log

## Entry 1 - Week 1 Lab
- Tool: GitHub Copilot Chat (and Antigravity coding assistant)
- What I asked: "Write a Python function average(grades) that returns the average of a list of numbers."
- What it gave me: A basic function returning `sum(grades) / len(grades)`.
- What was wrong or missing: It did not handle an empty list (`[]`), which raises a `ZeroDivisionError` instead of returning `0` as required by the lab rule.
- How I checked it: Ran `python -m pytest` locally against `test_grades.py` (all 4 tests passed after the fix).
- What I changed: Added an `if not grades: return 0` guard in `grades.py` and wrote an extra test (`test_float_result`) to confirm decimal precision is preserved.
