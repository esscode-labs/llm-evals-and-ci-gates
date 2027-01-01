# Lab 6: Calibrate a stub judge

Lesson 06 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Fixture: `data/fixtures/ev/lab-06/` (the expected answers are used only by the check).

1. Read the anchors in `data/fixtures/ev/lab-06/scenarios.json`: human score, judge score and length of each reply.
2. Fill `agreement`, `weighted_kappa`, `mean_offset`, `length_bias`, `order_flip_rate`, `best_threshold`, `threshold_accuracy` and `held_out_check`.
3. Run `python -m checks lab-06`.

## Break it on purpose

Report the accuracy of the threshold on the same anchors you picked it on, and compare it with the held-out number from `held_out_check`.

## Expected result

The check prints `PASS lab-06`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-calibrate-stub-judge/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
