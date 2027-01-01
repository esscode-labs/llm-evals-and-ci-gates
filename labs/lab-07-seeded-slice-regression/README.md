# Lab 7: A seeded slice regression

Lesson 07 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-07/` (the expected answers are used only by the check).

1. Read `data/baseline.json`, the stored results of the good build.
2. Fill `rates`, `delta_report`, `regressed` and `verdict`; one candidate hides a regression in one topic.
3. Run `python -m checks lab-07`.

## Break it on purpose

Raise `min_n` above the slice size and watch the hidden regression disappear from the report.

## Expected result

The check prints `PASS lab-07`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-seeded-slice-regression/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
