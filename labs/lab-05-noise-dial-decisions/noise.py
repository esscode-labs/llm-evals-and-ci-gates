"""Lab 5 starter: is a score difference real or luck? (pass rates of repeated runs, stdlib only)

`runs` is a list of pass rates, one per repeated run of the same build on the same set.

mean(xs)               the average, rounded to 3 decimals
stdev(xs)              the sample standard deviation (divide by n - 1), rounded to 3 decimals; 0.0 for fewer than 2 values
interval(xs)           [low, high]: mean -/+ 2 * stdev / sqrt(n), each rounded to 3 decimals
verdict(old, new)      compare two lists of run rates. delta = mean(new) - mean(old) and
                       half = 2 * sqrt(stdev(old)**2 / len(old) + stdev(new)**2 / len(new)).
                       "better" when delta - half > 0, "worse" when delta + half < 0, otherwise "noise"
runs_needed(sd, delta) how many runs make 2 * sd / sqrt(n) at most `delta`: ceil((2 * sd / delta) ** 2)
"""

import math


def mean(xs):
    # TODO
    return 0.0


def stdev(xs):
    # TODO
    return 0.0


def interval(xs):
    # TODO
    return [0.0, 0.0]


def verdict(old, new):
    # TODO
    return "noise"


def runs_needed(sd, delta):
    # TODO
    return 0
