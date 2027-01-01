"""Lab 5: scenarios from data/fixtures/ev/lab-05/ against the student's noise.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "noise.py", "lab-05")
