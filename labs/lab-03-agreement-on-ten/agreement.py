"""Lab 3 starter: how well do two people score the same replies? (synthetic scores from two raters)

a and b are lists of labels of the same length (for example "ok" and "bad"), one label per reply.

percent_agreement(a, b)   the share of replies with the same label, rounded to 3 decimals
cohens_kappa(a, b)        agreement beyond chance, rounded to 3 decimals: (po - pe) / (1 - pe), where po is the
                          percent agreement and pe is the chance agreement, the sum over labels of
                          (share of a with that label) * (share of b with that label). When pe is 1, return 1.0.
disagreements(a, b)       the positions (0-based) where the labels differ
rubric_verdict(a, b)      "stable" when kappa is at least 0.6, "rewrite the rubric" otherwise
"""


def percent_agreement(a, b):
    # TODO
    return 0.0


def cohens_kappa(a, b):
    # TODO
    return 0.0


def disagreements(a, b):
    # TODO
    return []


def rubric_verdict(a, b):
    # TODO
    return "stable"
