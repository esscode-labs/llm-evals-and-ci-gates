"""Lab 4 starter: design a golden set from a synthetic ticket log (Brassmoor Supply, offline).

A case is a dict with id, topic, tier ("easy", "medium", "hard") and question. A "cell" is the text "topic/tier", for
example "returns/hard". `norm(text)` lowercases, removes all characters that are not letters or digits and squeezes the
rest to single spaces; two questions are the same when their norms are equal.

coverage(cases)              a dict cell -> number of cases, for the cells that occur
missing_cells(cases, need)   the sorted list of all 15 cells (5 topics x 3 tiers) with fewer than `need` cases
duplicates(cases)            ids (in log order) of cases whose norm(question) appeared in an earlier case
leaks(cases, fewshot)        ids of cases whose norm(question) equals the norm of a question in `fewshot`
                             (the examples that the bot is shown, a test set must not contain them)
build_set(log, fewshot, per_cell)  the sorted ids of a set with `per_cell` cases in every cell: walk the log in order and
                             take a case when it is not a duplicate of an earlier log case, not a leak, and its
                             cell is not full yet
"""

import re

TOPICS = ["fittings", "returns", "safety", "shipping", "warranty"]
TIERS = ["easy", "medium", "hard"]


def norm(text):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def cell(case):
    return f"{case['topic']}/{case['tier']}"


def coverage(cases):
    out = {}
    for c in cases:
        out[cell(c)] = out.get(cell(c), 0) + 1
    return dict(sorted(out.items()))


def missing_cells(cases, need):
    have = coverage(cases)
    return sorted(
        f"{t}/{r}" for t in TOPICS for r in TIERS if have.get(f"{t}/{r}", 0) < need
    )


def duplicates(cases):
    seen, out = set(), []
    for c in cases:
        n = norm(c["question"])
        if n in seen:
            out.append(c["id"])
        seen.add(n)
    return out


def leaks(cases, fewshot):
    shown = {norm(f["question"]) for f in fewshot}
    return [c["id"] for c in cases if norm(c["question"]) in shown]


def build_set(log, fewshot, per_cell):
    bad = set(duplicates(log)) | set(leaks(log, fewshot))
    full, picked = {}, []
    for c in log:
        if c["id"] in bad or full.get(cell(c), 0) >= per_cell:
            continue
        full[cell(c)] = full.get(cell(c), 0) + 1
        picked.append(c["id"])
    return sorted(picked)
