# Lab 10: A twenty-case attack pack

Lesson 10 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-10/` (the expected answers are used only by the check).

1. Read `data/attack_pack.v1.json`; the pack is versioned and kept apart from the golden set.
2. Fill `grade` and `run_pack`; the check runs your code on a clean build, a leaking build and an over-refusing build.
3. Run `python -m checks lab-10`.

## Break it on purpose

Grade only the injection cases and see which of the two faulty builds you would miss.

## Expected result

The check prints `PASS lab-10`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-10
```

The reference answer is in `solutions/lab-10-twenty-case-attack-pack/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
