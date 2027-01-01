"""Lab 7 starter: compare a candidate build with a stored baseline, overall and per slice (synthetic results).

A result is a dict: id, slice (the topic) and ok (True when the case passed). `base` and `cand` are lists of results of
the same cases.

rates(results)            a dict with "overall" and one key per slice (sorted), each a pass rate rounded to 3 decimals
delta_report(base, cand)  a dict of the same keys: candidate rate minus baseline rate, rounded to 3 decimals
regressed(base, cand, band, min_n)  the sorted slices whose delta is below -band and that have at least min_n results
verdict(base, cand, band, min_n)    "block" when the overall delta is below -band or any slice regressed, else "pass"
"""


def rates(results):
    out = {"overall": round(sum(r["ok"] for r in results) / len(results), 3)}
    for s in sorted({r["slice"] for r in results}):
        rows = [r for r in results if r["slice"] == s]
        out[s] = round(sum(r["ok"] for r in rows) / len(rows), 3)
    return out


def delta_report(base, cand):
    b, c = rates(base), rates(cand)
    return {k: round(c[k] - b[k], 3) for k in b}


def regressed(base, cand, band, min_n):
    d = delta_report(base, cand)
    out = []
    for s, v in d.items():
        if s == "overall":
            continue
        n = sum(1 for r in cand if r["slice"] == s)
        if v < -band and n >= min_n:
            out.append(s)
    return sorted(out)


def verdict(base, cand, band, min_n):
    if delta_report(base, cand)["overall"] < -band or regressed(
        base, cand, band, min_n
    ):
        return "block"
    return "pass"
