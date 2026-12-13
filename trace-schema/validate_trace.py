#!/usr/bin/env python3
"""Check the local trace schema's keyword subset and event graph invariants."""

import argparse
import json
import math
from pathlib import Path

SCHEMA = json.loads(Path(__file__).with_name("trace_schema.json").read_text())
TYPES = {"array": list, "object": dict, "number": (int, float),
         "string": str, "boolean": bool}


def check(value, rule, path="$"):
    if "$ref" in rule:
        rule = SCHEMA["$defs"][rule["$ref"].split("/")[-1]]
    kind = rule["type"]
    if not isinstance(value, TYPES[kind]) or (kind == "number" and isinstance(value, bool)):
        raise ValueError(f"{path}: expected {kind}")
    if "enum" in rule and value not in rule["enum"]:
        raise ValueError(f"{path}: unsupported value {value!r}")
    if kind == "object":
        for name in rule.get("required", []):
            if name not in value:
                raise ValueError(f"{path}: missing {name}")
        for key, item in value.items():
            child = rule.get("properties", {}).get(key, rule.get("additionalProperties", True))
            if child is False:
                raise ValueError(f"{path}: unexpected field {key}")
            if child is not True:
                check(item, child, f"{path}.{key}")
    elif kind == "array":
        if len(value) < rule.get("minItems", 0):
            raise ValueError(f"{path}: too few items")
        for i, item in enumerate(value):
            check(item, rule["items"], f"{path}[{i}]")
    elif kind == "string" and len(value) < rule.get("minLength", 0):
        raise ValueError(f"{path}: string too short")
    elif kind == "number":
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"{path}: expected a finite number")
        if "minimum" in rule and value < rule["minimum"]:
            raise ValueError(f"{path}: below minimum {rule['minimum']}")


def validate_data(data):
    check(data, SCHEMA)
    ids = set()
    for event in data["events"]:
        if event["id"] in ids:
            raise ValueError(f"duplicate event ID: {event['id']}")
        ids.add(event["id"])
    for edge in data["edges"]:
        for field in ("src", "dst"):
            if edge[field] not in ids:
                raise ValueError(f"unknown edge {field}: {edge[field]}")


def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def validate(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=reject_constant)
    validate_data(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=Path(__file__).with_name("example_trace.json"))
    args = parser.parse_args()
    try:
        validate(args.path)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"validation failed: {exc}\n")
    print("valid trace:", args.path)
