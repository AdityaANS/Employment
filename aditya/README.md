# AskDocs

30-day build: an internal knowledge assistant.
Plan: https://adityaans.github.io/Employment/

## Setup (once)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

## Daily loop

1. Work through the day's folder (`day01/`, `day02/`, …).
2. Run the tests until they pass: `pytest day01/ -v`
3. Commit: `git add -A && git commit -m "day 1: python core"`
4. Check the day off on the plan page.
