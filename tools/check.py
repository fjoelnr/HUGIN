"""Offline design checks. No inference, provider calls or experiment execution."""
import hashlib
import json
import re
from copy import deepcopy
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "contracts/hugin.schema.json").read_text())
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
records = json.loads((ROOT / "contracts/example.json").read_text())


def digest(record):
    data = json.dumps(record, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()


def valid(chain):
    previous = None
    ids = set()
    for spec, record in zip(schema["oneOf"], chain, strict=True):
        if not validator.is_valid(record) or record["id"] in ids:
            return False
        if record["kind"] != spec["properties"]["kind"]["const"]:
            return False
        if record["parent"] != previous:
            return False
        ids.add(record["id"])
        previous = digest(record)
    return True


def score(candidates, visible, hidden):
    """Four complete 16-bit tables, row order 0000 through 1111."""
    if len(candidates) != 4 or any(
        not isinstance(x, str) or not re.fullmatch("[01]{16}", x)
        for x in candidates
    ):
        return 0, 0, True
    best = max(candidates, key=lambda x: sum(x[i] == y for i, y in visible.items()))
    return (sum(best[i] == y for i, y in hidden.items()) / len(hidden),
            len(set(candidates)) / 4, False)


if __name__ == "__main__":
    if not valid(records):
        raise ValueError("Invalid fixture")
    for index, field, value in [(0, "version", "2"), (1, "parent", "0"*64),
                                (2, "id", "demo-0"), (6, "write", True)]:
        bad = deepcopy(records)
        bad[index][field] = value
        if valid(bad):
            raise ValueError(field)
    bad = deepcopy(records)
    bad[-1]["payload"]["reviewOnly"] = False
    if valid(bad):
        raise ValueError("Review bypass")
    a, b = "0"*16, "1"*16
    for tables, expected in [([a]*4, (1, .25, False)),
                             ([b, a, b, a], (1, .5, False)),
                             ([a, b, a, b], (1, .5, False)),
                             (["01"+"0"*14, a, b, b], (0, .75, False)),
                             ([a], (0, 0, True))]:
        if score(tables, {0: "0"}, {1: "0"}) != expected:
            raise ValueError("Score mismatch")
    print("Schema, chain, five rejection cases and five scoring cases passed")
