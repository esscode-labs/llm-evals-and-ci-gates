"""Registry of the lab checks. Each lab has its own module checks/lab_NN.py with `def check(d)` (d = the lab folder under
labs/ or solutions/). A check raises checks.lib.Fail(message, hint) on failure. Lab 12 is the capstone (checks/cap.py)."""

from . import lab_01, lab_02, lab_03, lab_04, lab_05, lab_06, lab_07, lab_08, lab_09, lab_10, lab_11, lab_12

CHECKS = {
    f"lab-{n:02d}": m.check
    for n, m in enumerate(
        [lab_01, lab_02, lab_03, lab_04, lab_05, lab_06, lab_07, lab_08, lab_09, lab_10, lab_11, lab_12], start=1
    )
}
