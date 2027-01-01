"""Lab 8: scenarios from data/fixtures/ev/lab-08/ against the student's gate.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "gate.py", "lab-08")
