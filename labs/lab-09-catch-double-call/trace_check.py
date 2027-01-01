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
    # TODO: collect the codes that apply
    return []
