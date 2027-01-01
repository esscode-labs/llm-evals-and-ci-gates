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
    return round(sum(x == y for x, y in zip(a, b)) / len(a), 3)


def cohens_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(lab) / n) * (b.count(lab) / n) for lab in set(a) | set(b))
    if pe == 1:
        return 1.0
    return round((po - pe) / (1 - pe), 3)


def disagreements(a, b):
    return [i for i, (x, y) in enumerate(zip(a, b)) if x != y]


def rubric_verdict(a, b):
    return "stable" if cohens_kappa(a, b) >= 0.6 else "rewrite the rubric"
