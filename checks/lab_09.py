"""Lab 9: scenarios from data/fixtures/ev/lab-09/ against the student's trace_check.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "trace_check.py", "lab-09")
