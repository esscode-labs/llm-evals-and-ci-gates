"""Helpers specific to this playground: scenario fixtures and student-function loading."""

import json

from .lib import Fail, data_json, load_module, need

FIX = "fixtures/ev"


def fx(rel):
    return data_json(f"{FIX}/{rel}")


def resolve(arg):
    """A scenario argument {"$file": "tickets.json", "slice": [a, b]} is replaced by the shared data file."""
    if isinstance(arg, dict) and "$file" in arg:
        rows = data_json(arg["$file"])
        if "slice" in arg:
            rows = rows[arg["slice"][0] : arg["slice"][1]]
        return rows
    return arg


def student_fn(d, filename, name):
    mod = load_module(d, filename)
    need(
        callable(getattr(mod, name, None)),
        f"{filename} has no function {name}()",
        f"keep the starter's `def {name}(...)` and fill it in",
    )
    return getattr(mod, name)


def call(fn, *args, **kwargs):
    """Call a student function; an exception becomes a Fail with a hint instead of a traceback."""
    try:
        return fn(*args, **kwargs)
    except Fail:
        raise
    except Exception as e:
        raise Fail(
            f"{fn.__name__}() raised {type(e).__name__}: {e}",
            "run the function by hand on one scenario from the fixture and read the error",
        )


def compare_codes(sid, got, exp):
    need(
        isinstance(got, list) and all(isinstance(x, str) for x in got),
        f"scenario {sid}: the function must return a list of strings, got {type(got).__name__}",
        "return a sorted list such as ['NO_GOAL']; an empty list means no findings",
    )
    if sorted(got) != sorted(exp):
        missing = sorted(set(exp) - set(got))
        extra = sorted(set(got) - set(exp))
        parts = []
        if missing:
            parts.append(f"missed {missing}")
        if extra:
            parts.append(f"reported by mistake {extra}")
        if not parts:
            parts.append("duplicates in the list")
        raise Fail(
            f"scenario {sid}: " + "; ".join(parts),
            "re-read the rule list in the starter and look at that scenario's input once more",
        )
    need(
        list(got) == sorted(got),
        f"scenario {sid}: the list is not sorted",
        "return sorted(...)",
    )


def compare(sid, got, exp):
    """Codes lists are compared as sets of codes; everything else must be equal after a JSON round trip."""
    if (
        isinstance(exp, list)
        and exp
        and all(isinstance(x, str) for x in exp)
        or exp == []
    ):
        if isinstance(got, list) and all(isinstance(x, str) for x in got) or got == []:
            return compare_codes(sid, got, exp)
    try:
        norm = json.loads(json.dumps(got))
    except TypeError:
        raise Fail(
            f"scenario {sid}: the result cannot be turned into JSON",
            "return plain lists, dicts, numbers and strings",
        )
    if norm != exp:
        raise Fail(
            f"scenario {sid}: expected {json.dumps(exp)[:160]} but got {json.dumps(norm)[:160]}",
            "run the function by hand on that scenario and compare each field with the rule in the starter",
        )


def compare_exact(sid, got, exp):
    """Order matters (a merge order): the answer must equal the expected value after a JSON round trip."""
    try:
        norm = json.loads(json.dumps(got))
    except TypeError:
        raise Fail(f"scenario {sid}: the result cannot be turned into JSON", "return plain lists, dicts, numbers and strings")
    if norm != exp:
        raise Fail(
            f"scenario {sid}: expected {json.dumps(exp)[:160]} but got {json.dumps(norm)[:160]}",
            "the order matters here: re-read the rule in the starter and run the function by hand on that scenario",
        )


def run_scenarios(d, filename, lab):
    """Generic check: scenarios are {id, fn, args}; expected[id] is the exact answer."""
    data = fx(f"{lab}/scenarios.json")
    exp = fx(f"{lab}/expected.json")
    fns = {}
    for sc in data["scenarios"]:
        name = sc["fn"]
        if name not in fns:
            fns[name] = student_fn(d, filename, name)
        got = call(fns[name], *[resolve(a) for a in sc["args"]])
        if sc.get("exact"):
            compare_exact(sc["id"], got, exp[sc["id"]])
        else:
            compare(sc["id"], got, exp[sc["id"]])
