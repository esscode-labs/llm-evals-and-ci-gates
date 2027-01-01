# Lab 11: Scrub a synthetic sample

Lesson 11 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-11/` (the expected answers are used only by the check).

1. Read the rules in the docstring of `scrub.py`; the log rows are synthetic and carry a consent flag.
2. Fill `scrub`, `leftover` and `candidates`.
3. Run `python -m checks lab-11`.

## Break it on purpose

Scrub the text "order B-99" and see why a short order number survives; write down what you would change.

## Expected result

The check prints `PASS lab-11`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-11
```

The reference answer is in `solutions/lab-11-scrub-synthetic-sample/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
