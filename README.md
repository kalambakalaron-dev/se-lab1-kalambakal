# se-lab1-kalambakal

## About me
- **Name:** Josh Aron G. Kalambakal
- **Section:** BSCS 3213L (9413-AY226)
- **Goal for this course:** Build clean, well-tested software using real industry workflows (Git, Scrum, CI/CD) and finish with a strong portfolio project.

## Project idea
**OncoTriage — Colorectal Cancer Early-Screening & Risk Companion**
A web application that helps patients and clinics track colorectal cancer screening reminders, family-history risk factors, and follow-up schedules so high-risk individuals get screened earlier.

## Setup
```text
$ git --version
git version 2.55.0.windows.3

$ python --version
Python 3.13.14

$ code --version
1.117.0
```

## Reflection
1. **What did the AI get right, and what did it get wrong or leave out?**
The AI quickly produced a clean, readable formula using `sum(grades) / len(grades)` for normal lists. However, it missed the empty-list edge case, which would crash with a `ZeroDivisionError` instead of returning `0` as specified by our lab rule.

2. **Why should you write tests before trusting AI-generated code?**
AI output often looks correct on the happy path while hiding subtle edge-case bugs. Running automated tests like `pytest` proves the code actually obeys every requirement instead of relying on guesswork.

3. **Why does it matter that your commits show your real name and email?**
Commit metadata provides clear accountability so teammates and instructors can verify who wrote each change. Linking commits to your real GitHub email also properly credits your contributions on your GitHub profile.
