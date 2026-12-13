import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

TRACE = Path(__file__).resolve().parents[1] / "trace-schema"
sys.path.insert(0, str(TRACE))
from validate_trace import validate_data

SAMPLE = json.loads((TRACE / "example_trace.json").read_text())


class TraceTests(unittest.TestCase):
    def test_example(self):
        validate_data(SAMPLE)

    def test_invalid(self):
        for field, value in [
            ("costs", {}), ("trace_id", ""), ("topology", "bogus"),
            ("rewards", "wrong"), ("unexpected", True), ("events", []),
            ("costs.tokens", True), ("costs.wall_clock_s", -1),
            ("costs.custom", -1), ("rewards.team", float("inf")),
            ("events.0.id", "e2"), ("events.0.t", "0"),
            ("events.0.type", "unknown"), ("events.0.agent", ""),
            ("edges.0.src", "invalid"), ("edges.0.dst", "invalid"),
            ("edges.0.extra", 0), ("edges.0.type", "invalid"),
        ]:
            data = deepcopy(SAMPLE)
            node = data
            *parts, name = field.split(".")
            for part in parts:
                node = node[int(part) if part.isdigit() else part]
            node[name] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_data(data)
