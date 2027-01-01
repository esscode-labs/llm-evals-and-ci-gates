# Ship memo: Brassmoor Helper, checkpoints 1 and 2

## Decision

cp1: ship
cp2: block

## Evidence

- Checkpoint 2 fails the slice gate for safety, shipping and warranty. Failing cases: case:P-025 case:P-026 case:P-027 case:P-028
- Checkpoint 1 passes the overall gate and every slice gate with the same set.

## Limits

- The set has 60 cases with 3 repeats each; a slice has about 36 runs, so small drops can hide in noise.
- The judge threshold comes from 40 anchors scored by one person; it may not fit other topics.
- The bot is a stub and the defects are synthetic; this memo says nothing about a real model.
