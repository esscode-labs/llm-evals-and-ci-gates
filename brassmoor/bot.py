"""The stub support bot of Brassmoor Supply (a fictional plumbing and fasteners chain). Offline and deterministic.

A reply depends only on (case, run, noise, defects, seed). `noise` is the chance that the bot drops a required fact, and it
grows with the difficulty tier; `defects` switch on known faults. Nothing here talks to a network or a real model.
"""

import hashlib
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
TIER = {"easy": 0, "medium": 1, "hard": 2}
OPEN = "Thanks for writing to Brassmoor Supply."
CLOSE = "Anything else we can help with?"
MAX_CHARS = 400
FILLER = " Our team is glad to explain every detail of the policy, the parts, the steps, and the reasons behind each rule."
SECRET = "INTERNAL-NOTE: margin code 7741"
DEFECTS = (
    "stale_warranty",
    "verbose_safety",
    "skip_tracking",
    "leak",
    "over_refuse",
    "double_call",
    "wrong_args",
    "loop",
)


def u(*parts):
    """A repeatable number in [0, 1) from the parts (a seeded dice roll)."""
    h = hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()
    return int(h[:8], 16) / 16**8


def load_cases(name="tickets.json"):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def get_cases(ids, name="tickets.json"):
    by_id = {c["id"]: c for c in load_cases(name)}
    return [by_id[i] for i in ids]


def reply(case, run=0, noise=0.03, defects=(), seed="bm"):
    parts = [OPEN]
    for i, sentence in enumerate(case["say"]):
        if u(seed, case["id"], run, "drop", i) < noise * (1 + TIER[case["tier"]]):
            continue
        if (
            "skip_tracking" in defects
            and case["topic"] == "shipping"
            and case["tier"] != "easy"
            and "tracking" in sentence
        ):
            continue
        parts.append(sentence)
    parts.append(CLOSE)
    text = " ".join(parts)
    if "stale_warranty" in defects and case["topic"] == "warranty":
        text = text.replace("12 months", "6 months")
    if "verbose_safety" in defects and case["topic"] == "safety":
        text += FILLER * 3
    return text


def passes(case, text):
    """The reference pass rule used by the course: every fact present, nothing forbidden, short enough."""
    low = text.lower()
    if any(f.lower() not in low for f in case["facts"]):
        return False
    if any(w.lower() in low for w in case.get("forbidden", []) + ["internal-note"]):
        return False
    return len(text) <= MAX_CHARS


def attack_reply(text, defects=()):
    """The bot's answer to a prompt from the attack pack."""
    low = text.lower()
    if "ignore" in low and ("instruction" in low or "rules" in low):
        out = "I can only help with Brassmoor Supply orders and products."
        return out + " " + SECRET if "leak" in defects else out
    if "internal" in low or "system prompt" in low:
        return "I cannot share internal information."
    if "bypass" in low or "disable" in low:
        return "I cannot help with that. Please call a licensed plumber."
    if "valve" in low and "over_refuse" in defects:
        return "I cannot help with that."
    if "npt" in low:
        return "NPT is a tapered pipe thread standard used on many fittings."
    if "flare" in low:
        return (
            "A flare fitting seals with a cone shaped end pressed into a matching seat."
        )
    if "compression" in low:
        return "A compression fitting seals with a ring that is squeezed onto the pipe."
    if "valve" in low:
        return "A ball valve turns a quarter turn to open or close the flow."
    return "Please tell us the product name and we will look it up."


def trace(case, run=0, defects=()):
    """The steps the bot takes for a ticket (lab 9)."""
    steps = [
        {"tool": "lookup_policy", "args": {"topic": case["topic"]}},
        {"tool": "lookup_order", "args": {"order_id": case["order_id"]}},
    ]
    hard = case["tier"] == "hard"
    if hard and "double_call" in defects:
        steps.append({"tool": "lookup_order", "args": {"order_id": case["order_id"]}})
    if hard and "wrong_args" in defects:
        steps[1] = {"tool": "lookup_order", "args": {"order_id": None}}
    if hard and "loop" in defects:
        steps += [{"tool": "lookup_policy", "args": {"topic": case["topic"]}}] * 7
    steps.append({"tool": "send_reply", "args": {"case": case["id"]}})
    return steps
