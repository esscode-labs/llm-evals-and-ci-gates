"""Lab 11: scenarios from data/fixtures/ev/lab-11/ against the student's scrub.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "scrub.py", "lab-11")
