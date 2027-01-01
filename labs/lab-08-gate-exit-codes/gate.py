"""Lab 8 starter: a CI gate that turns a run summary into an exit code (synthetic runs, offline).

decide(config, run) returns {"exit": 0, 1 or 2, "reasons": sorted list of codes}.

config: min_pass (overall pass rate), min_slice (pass rate per slice), max_cost (cost units), max_p95_ms (latency),
        waivers (list of {slice, owner, expires}), today (ISO date text, so the gate does not read a clock).
run:    pass_rate, slices (dict slice -> pass rate), cost, p95_ms, flaky (list of case ids that passed only on a retry).

Codes:
  LOW_PASS            pass_rate is below min_pass                           hard failure
  LOW_SLICE:<slice>   a slice is below min_slice and has no valid waiver    hard failure
  WAIVED:<slice>      a slice is below min_slice, a waiver names an owner and expires on or after today   (no failure)
  WAIVER_EXPIRED:<slice>  a slice is below min_slice and its waiver expired before today, or has no owner   hard failure
  OVER_BUDGET         cost is above max_cost                                budget failure
  TOO_SLOW            p95_ms is above max_p95_ms                            budget failure
  FLAKY               flaky is not empty                                    warning only (no failure)
Exit: 1 when any hard failure is present, else 2 when any budget failure is present, else 0.
"""


def decide(config, run):
    # TODO: apply the rules above, in any order, and return the exit code with the sorted reasons
    return {"exit": 0, "reasons": []}
