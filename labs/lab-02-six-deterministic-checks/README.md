# Lab 2: Six deterministic checks

Lesson 02 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-02/` (the expected answers are used only by the check).

1. Read the six rules in the docstring of `det_checks.py`.
2. Fill the six check functions and `failed_checks`.
3. Run `python -m checks lab-02`.

## Break it on purpose

Add a seventh check that fails every reply with a non-ASCII letter, run it on a reply that starts with "Hello José", and write down who it would punish.

## Expected result

The check prints `PASS lab-02`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-six-deterministic-checks/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
