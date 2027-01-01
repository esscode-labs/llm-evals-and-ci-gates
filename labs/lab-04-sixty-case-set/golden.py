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
    # TODO: count the cases per cell
    return {}


def missing_cells(cases, need):
    # TODO: all cells that have fewer than `need` cases
    return []


def duplicates(cases):
    # TODO: ids of cases whose question was already seen
    return []


def leaks(cases, fewshot):
    # TODO: ids of cases that are in the few-shot examples
    return []


def build_set(log, fewshot, per_cell):
    # TODO: pick per_cell clean cases for every cell
    return []
