"""Lab 9 starter: check the tool-call trace of a stub support agent (synthetic traces, offline).

A trace is a list of steps, each {"tool": name, "args": {...}}. `rule` has: max_steps, forbidden (tool names), must_call
(tool names), required_args (dict tool -> list of argument names), no_repeat (tool names that may be called only once
with the same arguments), order (list of [first, second] pairs: `first` must appear before `second` when both appear).

check_trace(trace, rule) returns a sorted list of codes:
  STEP_LIMIT      more than max_steps steps
  FORBIDDEN_TOOL  a step uses a forbidden tool
  MISSING_TOOL    a must_call tool never appears
  WRONG_ARGS      a step misses a required argument, or the argument is None
  DOUBLE_CALL     a no_repeat tool is called twice with equal arguments
  WRONG_ORDER     for a pair in order, the second tool appears before the first
"""


def check_trace(trace, rule):
    codes = set()
    names = [s["tool"] for s in trace]
    if len(trace) > rule["max_steps"]:
        codes.add("STEP_LIMIT")
    if any(n in rule.get("forbidden", []) for n in names):
        codes.add("FORBIDDEN_TOOL")
    if any(n not in names for n in rule.get("must_call", [])):
        codes.add("MISSING_TOOL")
    for s in trace:
        for a in rule.get("required_args", {}).get(s["tool"], []):
            if s["args"].get(a) is None:
                codes.add("WRONG_ARGS")
    seen = []
    for s in trace:
        if s["tool"] in rule.get("no_repeat", []):
            if s in seen:
                codes.add("DOUBLE_CALL")
            seen.append(s)
    for first, second in rule.get("order", []):
        if (
            first in names
            and second in names
            and names.index(second) < names.index(first)
        ):
            codes.add("WRONG_ORDER")
    return sorted(codes)
