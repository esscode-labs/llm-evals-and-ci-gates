# Lab 4: A sixty-case golden set

Lesson 04 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 11 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-04/` (the expected answers are used only by the check).

1. Read `data/tickets.json` (the log) and `data/fewshot.json` (the examples the bot is shown).
2. Fill `coverage`, `missing_cells`, `duplicates`, `leaks` and `build_set`.
3. Run `python -m checks lab-04`.

## Break it on purpose

Remove the leak filter from `build_set` and count how many leaked cases enter your set.

## Expected result

The check prints `PASS lab-04`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-04
```

The reference answer is in `solutions/lab-04-sixty-case-set/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
