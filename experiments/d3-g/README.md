# D3-G - statistical recalculation

This package recalculates archived aggregate scores, not their derivation from trajectories, an exact historical replay, or an independent replication. Release is subject to the author's approval.

- `reference.json`: minimally projected historical reference, with pseudonymous receiver positions.
- `verify.py`: standalone statistical checker; no EIGEN dependency.
- `PROTOCOL.md`: fixed analysis and limitations.
- `SCHEMA.md`: field contract.
- `requirements.txt`: pinned numerical dependency for the verified recalculation environment.
- `SHA256SUMS`: payload integrity manifest, with paths relative to the repository root. The manifest itself is excluded from self-hashing. Check from the repository root with `sha256sum -c experiments/d3-g/SHA256SUMS`.

## Recalculation environment

The recalculation environment uses CPython 3.11.15 and NumPy 2.4.4 on Linux x86-64. These are the versions used for the package check, not necessarily the original historical simulation environment. No GPU or model code is needed.

From the repository root, using CPython 3.11.15:

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r experiments/d3-g/requirements.txt
.venv/bin/python -B experiments/d3-g/verify.py
```

Expected output begins with `Aggregate references agree: CONFIRME (conditional statistical route only).` The script reads the adjacent JSON by default, writes nothing, and exits nonzero on a discrepancy. Exit zero means agreement of the projected aggregates and conditional statistical route only; it does not establish that historical fatal conditions were absent, rule out SUSPENDU, authenticate provenance, validate B2, or establish replay or replication. Exact historical Python/NumPy versions remain unknown. The historical bootstrap uses legacy NumPy RandomState; other numerical environments are not qualified by this check.

The historical claim concerns frequency of feeding episodes in this constructed device during a fixed test window, not amount of food, energy, survival, learning mechanism or a general property of neural systems. A matching archive calculation does not establish experimental validity. JP alone decides any release, citation and license.
