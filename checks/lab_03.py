"""Lab 3: scenarios from data/fixtures/ev/lab-03/ against the student's agreement.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "agreement.py", "lab-03")
