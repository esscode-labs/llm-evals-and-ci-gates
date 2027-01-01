"""Lab 12: the capstone. The scorer in checks/cap.py gives three scores of 100."""

from pathlib import Path

from . import cap
from .lib import Fail


def check(d):
    r = cap.score(Path(d))
    line = f"{r['defects']}/{r['false_alarms']}/{r['memo']}"
    det = r["detail"]
    print(
        f"     defects/false alarms/memo: {line}  (caught {det['caught']}; cp1 reasons {det['cp1_reasons']})"
    )
    if (r["defects"], r["false_alarms"], r["memo"]) != (100, 100, 100):
        gaps = []
        if r["defects"] < 100:
            missed = sorted(set(cap.DEFECT_TOPICS) - set(det["caught"]))
            gaps.append(
                f"the gate did not flag the slices {missed} on checkpoint 2: raise min_slice or cover those topics"
            )
        if r["false_alarms"] < 100:
            gaps.append(
                f"the gate raised {det['cp1_reasons']} on the healthy checkpoint 1: lower a threshold or add repeats"
            )
        gaps += det["memo_notes"]
        raise Fail(
            f"score {line}, not 100/100/100",
            "; ".join(gaps) or "compare your files with the lab README",
        )
