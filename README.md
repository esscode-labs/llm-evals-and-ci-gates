# LLM Evals and CI Gates: playground

For use with the course. Synthetic data, a fictional chain (Brassmoor Supply, plumbing and fasteners); nothing here is a real company, repository, model or benchmark. Last reviewed: January 2027.

Practice repository for the course on testing an LLM app like software: building a golden set, measuring noise, calibrating a judge, keeping baselines and wiring a CI gate that blocks a bad build and lets a good one through. Every lab runs **offline** with the Python standard library only: no network, no server, no key and **no real model**. The "model" is a stub: `brassmoor/bot.py` is a deterministic support bot with a seeded noise dial and switchable defects (a stale fact, a reply that is too long, a skipped sentence, a leak, a double tool call). Each lab is a small function set you write (a run comparer, six checks, an agreement score, a set builder, a noise test, a judge calibrator, a slice regression report, a gate, a trace checker, an attack pack runner, a scrubber); the last lab is a capstone of golden set, gate, judge threshold and ship memo graded by a scorer. pytest is used only for this repository's own tests.

The rules the checks use (for example: a reply passes when every fact is present, nothing forbidden appears and it is short enough; a gate fails hard on a low slice unless a named owner holds an unexpired waiver) are **course rules** so that you can test your code. They are teaching choices, not standards, and every number in the data is an invented, labelled example.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs pytest by itself).
3. In the terminal run `python -m checks all`. You should see 12 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `brassmoor/bot.py`: the stub bot. `reply(case, run, noise, defects)` gives a reply; a different `run` number is a new roll of the dice, the same arguments always give the same reply.
- `data/`: the ticket log, the few-shot examples, the capstone pool and anchors, the versioned attack pack and the fixtures the checks use (`data/fixtures/ev/lab-NN/`). The expected answers sit next to the scenarios.
- `solutions/`: the reference solutions. Open them only after you try.
- `checks/`: `python -m checks lab-03` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `--solutions` checks the reference solutions. `checks/cap.py` is the lab 12 scorer.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the scorer gives 100 to the reference solution and punishes a gate that is too strict or too loose.

## Labs

| Lab | Lesson | Folder | You write |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-run-twice-differ/` | `run_twice.py` |
| 02 | 2 | `labs/lab-02-six-deterministic-checks/` | `det_checks.py` |
| 03 | 3 | `labs/lab-03-agreement-on-ten/` | `agreement.py` |
| 04 | 4 | `labs/lab-04-sixty-case-set/` | `golden.py` |
| 05 | 5 | `labs/lab-05-noise-dial-decisions/` | `noise.py` |
| 06 | 6 | `labs/lab-06-calibrate-stub-judge/` | `calibrate.py` |
| 07 | 7 | `labs/lab-07-seeded-slice-regression/` | `regress.py` |
| 08 | 8 | `labs/lab-08-gate-exit-codes/` | `gate.py` |
| 09 | 9 | `labs/lab-09-catch-double-call/` | `trace_check.py` |
| 10 | 10 | `labs/lab-10-twenty-case-attack-pack/` | `attack_pack.py` |
| 11 | 11 | `labs/lab-11-scrub-synthetic-sample/` | `scrub.py` |
| 12 | 12 | `labs/lab-12-capstone/` | `golden.json`, `gate.json`, `judge.json`, `memo.md` |

## Honest limits

- The bot is a fake. A real model fails in more ways and in less tidy ways than these five defects, and its noise is not a single number.
- Lab 5 uses a small table of t values (a 95% interval) and a "same items, two builds" pairing. With very few runs the interval is still wide and rough: a bootstrap or a bigger set is the honest answer. The lesson says so.
- The stub judge biases are built in so that you can find them; a real judge has biases you must measure the same way.
- Pattern checks (labs 2, 10 and 11) catch known shapes only; a scrubber or an attack pack is a floor, not a guarantee.
- Units in the budget rules are labelled examples, not prices and not token counts.
- No lab talks to a model, a tracker or a CI service. Exit codes are values your function returns.
