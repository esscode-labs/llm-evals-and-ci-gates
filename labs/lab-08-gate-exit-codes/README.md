# Lab 8: Gate exit codes

Lesson 08 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 11 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-08/` (the expected answers are used only by the check).

1. Read the rules and codes in the docstring of `gate.py`.
2. Fill `decide`; the scenarios are ten runs of candidate builds with waivers and budgets.
3. Run `python -m checks lab-08`.

## Break it on purpose

Change a waiver date to the day before `today` and check that the gate fails again.

## Expected result

The check prints `PASS lab-08`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-08
```

The reference answer is in `solutions/lab-08-gate-exit-codes/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
