"""Lab 1 starter: run the same bot twice and see that the answers differ (synthetic data, stub bot, offline).

Use `brassmoor.bot`: `get_cases(ids)` gives the cases, `reply(case, run=0, noise=...)` gives one reply (a different `run`
number is a different roll of the dice) and `passes(case, reply)` is the course's pass rule.

differing(ids, noise)        ids (sorted) whose reply for run 0 is not the same text as the reply for run 1
flip_rate(ids, noise)        the share of those ids, rounded to 3 decimals
run_rates(ids, noise, runs)  a list with the pass rate (rounded to 3 decimals) of each run number 0..runs-1
"""

from brassmoor.bot import get_cases, passes, reply


def differing(ids, noise):
    # TODO: compare the reply of run 0 with the reply of run 1 for every case
    return []


def flip_rate(ids, noise):
    # TODO: the share of ids that differ, rounded to 3 decimals
    return 0.0


def run_rates(ids, noise, runs):
    # TODO: for each run number, the share of cases that pass
    return []
