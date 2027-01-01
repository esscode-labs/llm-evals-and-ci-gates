"""Lab 6 starter: calibrate a stub judge against human scores (synthetic anchors, offline).

`anchors` is a list of dicts: id, human (1 to 5), judge (1 to 5) and chars (length of the reply). A reply passes when
its score is at least 4. `pairs` is a list of dicts with first (the winner "A" or "B" the judge named), swapped (the winner
the judge named after the two replies swapped places, translated back to the original letters) and human.

agreement(anchors)        the share of anchors where judge == human, rounded to 3 decimals (the raw share: it ignores
                          chance and treats a miss by one point like a miss by four)
weighted_kappa(anchors)   quadratic weighted kappa on the 1 to 5 scale, rounded to 3 decimals: 1 - sum(w * observed) /
                          sum(w * expected), where w[i][j] = (i - j) ** 2 / 16, observed is the share of anchors with
                          human i and judge j, expected is the share you would get if judge and human were independent
                          (row share of human i times column share of judge j). 1.0 when there is nothing to expect
                          (the expected sum is 0)
mean_offset(anchors)      the average of (judge - human), rounded to 3 decimals
length_bias(anchors)      the Pearson correlation between chars and (judge - human), rounded to 3 decimals (0.0 when
                          either side has no spread)
order_flip_rate(pairs)    the share of pairs where first != swapped, rounded to 3 decimals
best_threshold(anchors)   the judge score t in 1..5 such that "judge >= t" matches "human >= 4" on the most anchors;
                          on a tie take the higher t
threshold_accuracy(anchors, t)
                          the share of anchors where (judge >= t) == (human >= 4), rounded to 3 decimals
held_out_check(anchors)   pick the threshold on half of the anchors and test it on the other half. fit = anchors[0::2],
                          test = anchors[1::2]. Return {"t": best_threshold(fit), "fit_accuracy": ..., "held_out_accuracy": ...,
                          "held_out_at_4": ...} where the accuracies come from threshold_accuracy (on fit and on test for
                          that t, and on test for t = 4)
"""

import math


def agreement(anchors):
    # TODO
    return 0.0


def weighted_kappa(anchors):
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


def threshold_accuracy(anchors, t):
    # TODO
    return 0.0


def held_out_check(anchors):
    # TODO
    return {}
