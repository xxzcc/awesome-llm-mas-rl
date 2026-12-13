#!/usr/bin/env python3
"""Refresh the JSON data block in the standalone, offline library."""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/index.html"


def csv_rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def catalog():
    frozen = {r["key"] for r in csv_rows("papers/snapshots/2026-05-04.csv")}
    evidence = {r["key"]: r for r in csv_rows("papers/stopping.csv")}
    records = []
    for p in csv_rows("papers/papers.csv"):
        snapshot = "May survey" if p["key"] in frozen else "Later addition"
        code = re.search(r"code: (https://github.com/[\w.-]+/[\w.-]+)", p["notes"])
        tags = [p["category"].replace("_", " ")]
        for prefix, field in [("Credit", "credit_granularity"), ("Reward", "reward_type"),
                              ("Topology", "orchestration_form")]:
            if p[field] != "NA":
                tags.append(f"{prefix} · {p[field]}")
        review = evidence.get(p["key"], {})
        if review:
            tags.append(review["stop_scope"])
        tags.append(snapshot)
        data = dict(p, corpus=snapshot, **review)
        filters = dict(category=[p["category"]], unit=[p["credit_granularity"]],
                       reward=[p["reward_type"]], topology=[p["orchestration_form"]],
                       corpus=[snapshot], stop=[review["stop_scope"]] if review else [])
        records.append(dict(source="MAS", data=data, summary=p["one_liner"],
                            url=p["url"].split(";")[0], code=code[1] if code else "",
                            proof=review.get("source_url"), tags=tags, snapshot=snapshot, filters=filters))
    return dict(title="Multi-agent RL for LLMs", records=records,
                intro="Explore team training, reward design, orchestration and evaluation.",
                note="Credit units include broad design signals. The stopping filter covers the six additional orchestrator papers reviewed in December. Other entries have no stopping label.",
                facets=dict(category="Category", unit="Credit unit", reward="Reward",
                            topology="Topology", corpus="Corpus", stop="Stopping evidence"))



def render():
    data = catalog()
    data["records"].sort(key=lambda r: (-int(r["data"]["year"]), r["data"]["title"].lower()))
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    start = '<script id="catalog" type="application/json">'
    before, rest = PAGE.read_text(encoding="utf-8").split(start)
    _, after = rest.split("</script>", 1)
    return before + start + payload + "</script>" + after


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = render()
    if args.check:
        if PAGE.read_text(encoding="utf-8") != output:
            parser.error("Stale explorer. Run python scripts/build_explorer.py")
    else:
        PAGE.write_text(output, encoding="utf-8")
