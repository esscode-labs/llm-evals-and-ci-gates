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
    return round(sum(xs) / len(xs), 3)


def stdev(xs):
    if len(xs) < 2:
        return 0.0
    m = sum(xs) / len(xs)
    return round(math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)), 3)


def interval(xs):
    m = sum(xs) / len(xs)
    sd = stdev_raw(xs)
    half = 2 * sd / math.sqrt(len(xs))
    return [round(m - half, 3), round(m + half, 3)]


def stdev_raw(xs):
    if len(xs) < 2:
        return 0.0
    m = sum(xs) / len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def verdict(old, new):
    delta = sum(new) / len(new) - sum(old) / len(old)
    half = 2 * math.sqrt(
        stdev_raw(old) ** 2 / len(old) + stdev_raw(new) ** 2 / len(new)
    )
    if delta - half > 0:
        return "better"
    if delta + half < 0:
        return "worse"
    return "noise"


def runs_needed(sd, delta):
    return math.ceil((2 * sd / delta) ** 2)
