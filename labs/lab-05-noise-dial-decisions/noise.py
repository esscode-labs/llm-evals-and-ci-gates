"""Lab 5 starter: is a score difference real or luck? (pass rates of repeated runs, stdlib only)

`runs` is a list of pass rates, one per repeated run of the same build on the same set.
T95 is given: the two-sided 95% critical value of Student's t by degrees of freedom. With few runs it is well above
2, which is why "mean -/+ 2 sd / sqrt(n)" is too narrow. `t_for(df)` takes the value of the largest listed df that is
at most `df` (a slightly wider, safer interval); above 30 it returns 1.96.

mean(xs)               the average, rounded to 3 decimals
stdev(xs)              the sample standard deviation (divide by n - 1), rounded to 3 decimals; 0.0 for fewer than 2 values
interval(xs)           [low, high]: mean -/+ t_for(n - 1) * stdev / sqrt(n), each rounded to 3 decimals
verdict(old, new)      compare two lists of run rates. delta = mean(new) - mean(old) and
                       half = t_for(min(n_old, n_new) - 1) * sqrt(stdev(old)**2 / n_old + stdev(new)**2 / n_new).
                       "better" when delta - half > 0, "worse" when delta + half < 0, otherwise "noise"
paired_verdict(old_items, new_items)
                       the same items scored under two builds (lists of 0 or 1 in the same order). Take the per-item
                       differences d = new - old and treat them as one sample: half = t_for(n - 1) * stdev(d) / sqrt(n),
                       delta = mean(d). Same three outcomes as verdict.
runs_needed(sd, delta) the smallest n (at least 2) with t_for(n - 1) * sd / sqrt(n) <= delta
"""


T95 = {
    1: 12.706,
    2: 4.303,
    3: 3.182,
    4: 2.776,
    5: 2.571,
    6: 2.447,
    7: 2.365,
    8: 2.306,
    9: 2.262,
    10: 2.228,
    15: 2.131,
    20: 2.086,
    30: 2.042,
}


def t_for(df):
    if df > 30:
        return 1.96
    usable = [k for k in T95 if k <= df]
    return T95[max(usable)] if usable else T95[1]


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


def paired_verdict(old_items, new_items):
    # TODO
    return "noise"


def runs_needed(sd, delta):
    # TODO
    return 0
