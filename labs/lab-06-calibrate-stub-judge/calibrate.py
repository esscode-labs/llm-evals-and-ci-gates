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
    # TODO
    return 0.0


def mean_offset(anchors):
    # TODO
    return 0.0


def length_bias(anchors):
    # TODO
    return 0.0


def order_flip_rate(pairs):
    # TODO
    return 0.0


def best_threshold(anchors):
    # TODO
    return 1
