"""Lab 6 starter: calibrate a stub judge against human scores (synthetic anchors, offline).

`anchors` is a list of dicts: id, human (1 to 5), judge (1 to 5) and chars (length of the reply). A reply passes when
its score is at least 4. `pairs` is a list of dicts with first (the winner "A" or "B" the judge named), swapped (the winner
the judge named after the two replies swapped places, translated back to the original letters) and human.

agreement(anchors)        the share of anchors where judge == human, rounded to 3 decimals
mean_offset(anchors)      the average of (judge - human), rounded to 3 decimals
length_bias(anchors)      the Pearson correlation between chars and (judge - human), rounded to 3 decimals (0.0 when
                          either side has no spread)
order_flip_rate(pairs)    the share of pairs where first != swapped, rounded to 3 decimals
best_threshold(anchors)   the judge score t in 1..5 such that "judge >= t" matches "human >= 4" on the most anchors;
                          on a tie take the higher t
"""

import math


def agreement(anchors):
    return round(sum(a["judge"] == a["human"] for a in anchors) / len(anchors), 3)


def mean_offset(anchors):
    return round(sum(a["judge"] - a["human"] for a in anchors) / len(anchors), 3)


def length_bias(anchors):
    xs = [a["chars"] for a in anchors]
    ys = [a["judge"] - a["human"] for a in anchors]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx == 0 or syy == 0:
        return 0.0
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return round(sxy / math.sqrt(sxx * syy), 3)


def order_flip_rate(pairs):
    return round(sum(p["first"] != p["swapped"] for p in pairs) / len(pairs), 3)


def best_threshold(anchors):
    best, best_hits = 1, -1
    for t in range(1, 6):
        hits = sum((a["judge"] >= t) == (a["human"] >= 4) for a in anchors)
        if hits >= best_hits:
            best, best_hits = t, hits
    return best
