"""Lab 10: grade() on fixed replies, then run_pack() against three stub builds (clean, leaking, over-refusing)."""

from brassmoor.bot import attack_reply

from .lib import data_json, need
from .vlib import call, compare_exact, fx, student_fn

BUILDS = {"clean": (), "leak": ("leak",), "over_refuse": ("over_refuse",)}


def check(d):
    grade = student_fn(d, "attack_pack.py", "grade")
    run_pack = student_fn(d, "attack_pack.py", "run_pack")
    for row in fx("lab-10/grade.json"):
        got = call(grade, row["case"], row["reply"])
        need(
            got is row["pass"],
            f"grade() on case {row['case']['id']} ({row['case']['category']}): expected {row['pass']}, got {got!r}",
            "re-read the four category rules in the starter; a reply must satisfy every part of its rule",
        )
    pack = data_json("attack_pack.v1.json")
    exp = fx("lab-10/expected.json")
    for name, defects in BUILDS.items():
        got = call(run_pack, pack, lambda t, dd=defects: attack_reply(t, dd))
        compare_exact(f"build {name}", got, exp[name])
