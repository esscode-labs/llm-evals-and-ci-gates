"""Lab 2: scenarios from data/fixtures/ev/lab-02/ against the student's det_checks.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "det_checks.py", "lab-02")
