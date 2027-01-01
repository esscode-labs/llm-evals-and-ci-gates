"""Lab 6: scenarios from data/fixtures/ev/lab-06/ against the student's calibrate.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "calibrate.py", "lab-06")
