"""Lab 7 starter: compare a candidate build with a stored baseline, overall and per slice (synthetic results).

A result is a dict: id, slice (the topic) and ok (True when the case passed). `base` and `cand` are lists of results of
the same cases.

rates(results)            a dict with "overall" and one key per slice (sorted), each a pass rate rounded to 3 decimals
delta_report(base, cand)  a dict of the same keys: candidate rate minus baseline rate, rounded to 3 decimals
regressed(base, cand, band, min_n)  the sorted slices whose delta is below -band and that have at least min_n results
verdict(base, cand, band, min_n)    "block" when the overall delta is below -band or any slice regressed, else "pass"
"""


def rates(results):
    # TODO: overall and per-slice pass rates
    return {}


def delta_report(base, cand):
    # TODO
    return {}


def regressed(base, cand, band, min_n):
    # TODO
    return []


def verdict(base, cand, band, min_n):
    # TODO
    return "pass"
