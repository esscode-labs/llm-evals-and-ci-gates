# Lab 12: Capstone, suite and ship memo

Lesson 12 of the course 'LLM Evals and CI Gates: Measure, Calibrate and Block Bad Builds'. About 11 minutes of guided work; the build is yours. Work in this folder; run commands from the playground root. Nothing here talks to a server, a network or a real model. All data is synthetic (the fictional chain Brassmoor Supply).

## Task

Two stub checkpoints of the support bot are hidden behind the scorer: checkpoint 1 is healthy (ordinary noise only), checkpoint 2 carries three defects you are not told about. You decide whether each one ships.

1. Open `golden.json` and fill `cases`: ids from `data/pool.json`, at least 6 per topic and every topic and tier covered (lab 4), and `repeats` (1 to 5). Cases times repeats must stay at most 240.
2. Open `gate.json` and set `min_pass` and `min_slice` from what you measured about noise (labs 5 and 7): high enough to catch a broken slice, low enough that a healthy build is not blocked.
3. Open `judge.json` and set `threshold` from the anchors in `data/capstone_anchors.json` (lab 6).
4. Run `python -m checks lab-12` to see your three scores. The failing cases of checkpoint 2 are not printed: find them by running your own set.
5. Write `memo.md`: a `## Decision` section with the lines `cp1: ship` or `cp1: block` and `cp2: ship` or `cp2: block`; an `## Evidence` section with at least three links such as `case:P-012` to cases that failed on checkpoint 2; a `## Limits` section with at least two bullet lines and the number of cases and repeats. Do not claim certainty.

## Break it on purpose

Set `min_slice` to 0.99 and watch the false alarms appear on the healthy checkpoint. Then set it to 0.1 and watch the defects slip through.

## Expected result

The check prints `PASS lab-12` when the three scores are 100 (defects caught, false alarms, memo).

## Check yourself

```
python -m checks lab-12
```

A reference answer is in `solutions/lab-12-capstone/`: open it after you pass. The thresholds and weights are course rules that you can test; they are teaching choices, not standards.
