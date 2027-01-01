# Lab 1: Run twice and see the difference

Lesson 01 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-01/` (the expected answers are used only by the check).

1. Read `brassmoor/bot.py`: `reply(case, run, noise)` is the stub bot, a new `run` number is a new roll of the dice.
2. Fill `differing`, `flip_rate` and `run_rates` in `run_twice.py`.
3. Run `python -m checks lab-01`.

## Break it on purpose

Call `flip_rate(ids, 0.0)` and then `flip_rate(ids, 0.3)` and explain why the first one is zero.

## Expected result

The check prints `PASS lab-01`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-run-twice-differ/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
