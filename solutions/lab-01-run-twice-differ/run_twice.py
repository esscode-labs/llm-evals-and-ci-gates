"""Lab 1 starter: run the same bot twice and see that the answers differ (synthetic data, stub bot, offline).

Use `brassmoor.bot`: `get_cases(ids)` gives the cases, `reply(case, run=0, noise=...)` gives one reply (a different `run`
number is a different roll of the dice) and `passes(case, reply)` is the course's pass rule.

differing(ids, noise)        ids (sorted) whose reply for run 0 is not the same text as the reply for run 1
flip_rate(ids, noise)        the share of those ids, rounded to 3 decimals
run_rates(ids, noise, runs)  a list with the pass rate (rounded to 3 decimals) of each run number 0..runs-1
"""

from brassmoor.bot import get_cases, passes, reply


def differing(ids, noise):
    out = []
    for case in get_cases(ids):
        if reply(case, run=0, noise=noise) != reply(case, run=1, noise=noise):
            out.append(case["id"])
    return sorted(out)


def flip_rate(ids, noise):
    return round(len(differing(ids, noise)) / len(ids), 3)


def run_rates(ids, noise, runs):
    cases = get_cases(ids)
    return [
        round(
            sum(passes(c, reply(c, run=r, noise=noise)) for c in cases) / len(cases), 3
        )
        for r in range(runs)
    ]
