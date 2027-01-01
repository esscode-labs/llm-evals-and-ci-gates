"""Hand-computed behaviour of the reference solutions, independent of the fixture files, and the capstone scorer."""

import json
import shutil

from checks import cap
from checks.lib import ROOT
from solutions_loader import load


def test_kappa_by_hand():
    m = load("lab-03-agreement-on-ten", "agreement.py")
    a = ["ok", "ok", "bad", "bad"]
    b = ["ok", "bad", "bad", "bad"]
    assert m.percent_agreement(a, b) == 0.75
    # po = 0.75, pe = 0.5 * 0.25 + 0.5 * 0.75 = 0.5, kappa = 0.5
    assert m.cohens_kappa(a, b) == 0.5
    assert m.rubric_verdict(a, b) == "rewrite the rubric"


def test_interval_and_runs_needed_by_hand():
    m = load("lab-05-noise-dial-decisions", "noise.py")
    assert m.mean([0.8, 0.9]) == 0.85
    assert m.stdev([0.8, 0.9]) == 0.071
    assert m.interval([0.8, 0.9, 0.85, 0.85]) == [0.785, 0.915]
    assert m.runs_needed(0.04, 0.02) == 19
    assert m.paired_verdict([1, 0, 0, 1], [1, 1, 1, 1]) == "noise"


def test_gate_priority_hard_before_budget():
    m = load("lab-08-gate-exit-codes", "gate.py")
    cfg = {"min_pass": 0.8, "min_slice": 0.5, "max_cost": 10, "max_p95_ms": 100, "today": "2027-01-01", "waivers": []}
    run = {"pass_rate": 0.7, "slices": {"a": 0.9}, "cost": 20, "p95_ms": 50, "flaky": []}
    assert m.decide(cfg, run) == {"exit": 1, "reasons": ["LOW_PASS", "OVER_BUDGET"]}


def test_scrub_and_candidates_by_hand():
    m = load("lab-11-scrub-synthetic-sample", "scrub.py")
    out = m.scrub("Ana Ruiz wrote from ana@example.test", "Ana Ruiz")
    assert out == "[NAME] wrote from [EMAIL]" and not m.leftover(out)
    assert m.leftover("call 555-010-2211")


def test_capstone_solution_scores_100_and_bad_gates_are_punished(tmp_path):
    sol = ROOT / "solutions/lab-12-capstone"
    r = cap.score(sol)
    assert (r["defects"], r["false_alarms"], r["memo"]) == (100, 100, 100)
    for name, gate, key, low in (
        ("strict", {"min_pass": 0.99, "min_slice": 0.99}, "false_alarms", True),
        ("loose", {"min_pass": 0.3, "min_slice": 0.1}, "defects", True),
    ):
        d = tmp_path / name
        shutil.copytree(sol, d)
        (d / "gate.json").write_text(json.dumps(gate), encoding="utf-8")
        res = cap.score(d)
        assert res[key] < 100, name
    d = tmp_path / "memo"
    shutil.copytree(sol, d)
    (d / "memo.md").write_text((sol / "memo.md").read_text(encoding="utf-8") + "\nThis is guaranteed.\n", encoding="utf-8")
    assert cap.score(d)["memo"] == 95


def test_capstone_rejects_a_set_over_budget(tmp_path):
    d = tmp_path / "x"
    shutil.copytree(ROOT / "solutions/lab-12-capstone", d)
    g = json.loads((d / "golden.json").read_text(encoding="utf-8"))
    g["repeats"] = 5
    (d / "golden.json").write_text(json.dumps(g), encoding="utf-8")
    try:
        cap.score(d)
    except Exception as e:  # Fail with a hint
        assert "budget" in str(e)
    else:
        raise AssertionError("expected the budget failure")
