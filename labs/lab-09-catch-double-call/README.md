# Lab 9: Catch the double call

Lesson 09 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-09/` (the expected answers are used only by the check).

1. Read the six codes in the docstring of `trace_check.py`.
2. Fill `check_trace`; the scenarios are traces of the stub bot with and without defects.
3. Run `python -m checks lab-09`.

## Break it on purpose

Remove `max_steps` from the rule and run the looping trace: what does the check say now?

## Expected result

The check prints `PASS lab-09`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-catch-double-call/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
