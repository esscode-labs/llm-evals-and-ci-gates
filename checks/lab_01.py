"""Lab 1: scenarios from data/fixtures/ev/lab-01/ against the student's run_twice.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "run_twice.py", "lab-01")
