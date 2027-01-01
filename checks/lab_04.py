"""Lab 4: scenarios from data/fixtures/ev/lab-04/ against the student's golden.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "golden.py", "lab-04")
