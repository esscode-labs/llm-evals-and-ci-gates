"""Lab 7: scenarios from data/fixtures/ev/lab-07/ against the student's regress.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "regress.py", "lab-07")
