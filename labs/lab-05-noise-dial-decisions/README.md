# Lab 5: Noise dial decisions

Lesson 05 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-05/` (the expected answers are used only by the check).

1. Read the formulas in `noise.py`; the scenarios hold the pass rates of six repeated runs of three builds.
2. Fill `mean`, `stdev`, `interval`, `verdict`, `paired_verdict` and `runs_needed`.
3. Run `python -m checks lab-05`.

## Break it on purpose

Compare two runs of the same build with only one repeat each and see what `verdict` says.

## Expected result

The check prints `PASS lab-05`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-05
```

The reference answer is in `solutions/lab-05-noise-dial-decisions/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
