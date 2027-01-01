# Lab 3: Agreement on ten replies

Lesson 03 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-03/` (the expected answers are used only by the check).

1. Read the formulas in the docstring of `agreement.py`.
2. Fill the four functions; the scenarios hold ten labels from each of two raters.
3. Run `python -m checks lab-03`.

## Break it on purpose

Make rater b label everything "ok" and watch percent agreement stay high while kappa falls.

## Expected result

The check prints `PASS lab-03`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-03
```

The reference answer is in `solutions/lab-03-agreement-on-ten/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
