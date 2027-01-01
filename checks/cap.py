"""The capstone scorer of lab 12. Standard library only; no network, no model.

The student folder holds golden.json, gate.json, judge.json and memo.md. The scorer runs the student's golden set on two
stub checkpoints of the Brassmoor bot, applies the student's gate to both, and gives three scores of 100:
  defects      how many of the three hidden defects the gate caught on checkpoint 2 (a defect is caught when the gate
               reports LOW_SLICE for the topic it lives in)
  false_alarms 100 when the gate stays quiet on the healthy checkpoint 1, less for every reason it raises there
  memo         the judge threshold, the memo structure, the decisions, the evidence links and the limits section
"""

import json
import re

from brassmoor import bot

from .lib import Fail, data_json, file, text

CP1 = ()
CP2 = ("stale_warranty", "verbose_safety", "skip_tracking")
DEFECT_TOPICS = ["safety", "shipping", "warranty"]
NOISE = 0.03
BANNED = ["guarantee", "100% safe", "no risk", "proves", "certain"]
TOPICS = ["fittings", "returns", "safety", "shipping", "warranty"]


def jfile(d, name, hint):
    p = file(d, name)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise Fail(f"{name} is not valid JSON ({e.msg}, line {e.lineno})", hint)


def load_golden(d):
    g = jfile(d, "golden.json", "fix the commas and quotes; the file holds {\"cases\": [...ids...], \"repeats\": 3}")
    pool = {c["id"]: c for c in bot.load_cases("pool.json")}
    ids = g.get("cases", [])
    reps = g.get("repeats")
    if not isinstance(ids, list) or not ids:
        raise Fail("golden.json has no cases", "list case ids from data/pool.json, for example 60 of them, about 12 per topic")
    if len(set(ids)) != len(ids) or any(i not in pool for i in ids):
        raise Fail("golden.json has an unknown or repeated case id", "use each id from data/pool.json at most once")
    if not isinstance(reps, int) or not 1 <= reps <= 5:
        raise Fail("golden.json needs repeats between 1 and 5", "pick repeats so that cases x repeats stays at most 240")
    if len(ids) * reps > 240:
        raise Fail(f"{len(ids)} cases x {reps} repeats is above the budget of 240 runs", "fewer cases or fewer repeats")
    cases = [pool[i] for i in ids]
    for t in TOPICS:
        n = sum(c["topic"] == t for c in cases)
        if n < 6:
            raise Fail(f"only {n} cases for the topic {t}; a slice needs at least 6", "add cases for every topic and every tier")
    for t in TOPICS:
        for r in ("easy", "medium", "hard"):
            if not any(c["topic"] == t and c["tier"] == r for c in cases):
                raise Fail(f"no case for {t}/{r}", "cover every topic and tier, as in lab 4")
    return cases, reps


def run_checkpoint(cases, reps, defects):
    per = {}
    for c in cases:
        oks = [bot.passes(c, bot.reply(c, run=r, noise=NOISE, defects=defects)) for r in range(reps)]
        per[c["id"]] = oks
    overall = sum(sum(v) for v in per.values()) / sum(len(v) for v in per.values())
    slices = {}
    for t in TOPICS:
        ids = [c["id"] for c in cases if c["topic"] == t]
        slices[t] = sum(sum(per[i]) for i in ids) / sum(len(per[i]) for i in ids)
    return {"overall": overall, "slices": slices, "per": per}


def gate_reasons(gate, res):
    for k in ("min_pass", "min_slice"):
        v = gate.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 < v <= 1:
            raise Fail(f"gate.json needs {k} as a number above 0 and at most 1", "see the lesson on gates: thresholds come from variance")
    reasons = []
    if res["overall"] < gate["min_pass"]:
        reasons.append("LOW_PASS")
    for t, v in res["slices"].items():
        if v < gate["min_slice"]:
            reasons.append(f"LOW_SLICE:{t}")
    return sorted(reasons)


def best_threshold(anchors):
    best, hits_best = 1, -1
    for t in range(1, 6):
        hits = sum((a["judge"] >= t) == (a["human"] >= 4) for a in anchors)
        if hits >= hits_best:
            best, hits_best = t, hits
    return best


def score(d):
    cases, reps = load_golden(d)
    gate = jfile(d, "gate.json", "the file holds {\"min_pass\": 0.8, \"min_slice\": 0.7}")
    r1, r2 = run_checkpoint(cases, reps, CP1), run_checkpoint(cases, reps, CP2)
    why1, why2 = gate_reasons(gate, r1), gate_reasons(gate, r2)
    caught = [t for t in DEFECT_TOPICS if f"LOW_SLICE:{t}" in why2]
    dim_defects = round(100 * len(caught) / len(DEFECT_TOPICS))
    dim_false = max(0, round(100 * (1 - len(why1) / (1 + len(TOPICS)))))
    failing2 = sorted(i for i, oks in r2["per"].items() if not any(oks))
    memo_points, memo_notes = memo_score(d, why1, why2, failing2)
    return {
        "defects": dim_defects,
        "false_alarms": dim_false,
        "memo": memo_points,
        "detail": {"cp1_reasons": why1, "cp2_reasons": why2, "caught": caught, "memo_notes": memo_notes},
        "failing2": failing2,
    }


def memo_score(d, why1, why2, failing2):
    pts, notes = 0, []
    anchors = data_json("capstone_anchors.json")
    j = jfile(d, "judge.json", "the file holds {\"threshold\": 4}")
    if j.get("threshold") == best_threshold(anchors):
        pts += 25
    else:
        notes.append("judge threshold is not the best one on data/capstone_anchors.json (use lab 6)")
    memo = text(d, "memo.md")
    low = memo.lower()
    heads = all(re.search(rf"^## {h}\s*$", memo, re.M) for h in ("Decision", "Evidence", "Limits"))
    if heads:
        pts += 15
    else:
        notes.append("memo needs the headings ## Decision, ## Evidence and ## Limits")
    want1 = "ship" if not why1 else "block"
    want2 = "ship" if not why2 else "block"
    if re.search(rf"^cp1:\s*{want1}\s*$", memo, re.M) and re.search(rf"^cp2:\s*{want2}\s*$", memo, re.M):
        pts += 20
    else:
        notes.append(f"the Decision section needs the lines 'cp1: {want1}' and 'cp2: {want2}' that match what your gate did")
    refs = set(re.findall(r"case:(P-\d{3})", memo))
    if len(refs & set(failing2)) >= 3:
        pts += 25
    else:
        notes.append("the Evidence section needs at least 3 links like case:P-012 to cases that failed on checkpoint 2")
    limits = memo.split("## Limits", 1)[-1] if "## Limits" in memo else ""
    bullets = [ln for ln in limits.splitlines() if ln.strip().startswith("- ")]
    if len(bullets) >= 2 and re.search(r"\d", limits):
        pts += 10
    else:
        notes.append("the Limits section needs at least two bullet lines and a number (how many cases and repeats)")
    if not any(b in low for b in BANNED):
        pts += 5
    else:
        notes.append("the memo makes a claim of certainty; remove words such as 'guarantee' or 'no risk'")
    return pts, notes
