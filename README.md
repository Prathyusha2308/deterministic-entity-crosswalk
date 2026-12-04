# Deterministic Entity Crosswalk

Resolve source customer IDs against approved exact keys and quarantine ambiguous candidates.

## Run and verify

Use Python 3.12+. Run `python demo.py` from this folder. The demo checks its results before printing them. Fixtures are synthetic and included in the script.

## Sample output

```text
S1 | M1 | matched
S2 | None | ambiguous
S3 | None | unmatched
S4 | None | unmatched
```
