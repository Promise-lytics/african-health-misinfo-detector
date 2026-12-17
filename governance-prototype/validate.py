"""Validate community data-use records against the draft schema, plus a
cross-field rule a JSON Schema cannot express. Requires: pip install jsonschema

Usage: python validate.py examples/valid_record.json [more.json ...]
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA = json.loads((Path(__file__).parent / "consent_record.schema.json").read_text())


def check(record):
    errors = [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}"
              for e in Draft202012Validator(SCHEMA).iter_errors(record)]
    if not errors:
        if not record["withdrawal"]["allowed"]:
            errors.append("withdrawal.allowed is false: this draft requires contributors to be able to withdraw")
    return errors


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        errs = check(json.loads(Path(p).read_text()))
        print(("OK   " if not errs else "FAIL ") + p)
        for e in errs:
            print("   -", e)
        bad += bool(errs)
    sys.exit(1 if bad else 0)
