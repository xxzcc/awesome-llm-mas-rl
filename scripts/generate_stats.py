#!/usr/bin/env python3
"""Generate reproducible paper-pool statistics for the survey artifact."""

import argparse
import csv
import io
import re
from contextlib import redirect_stdout
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers" / "papers.csv"
EXCLUDED = ROOT / "papers" / "excluded.csv"


def load_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def print_counter(title, values):
    counts = Counter(values)
    print(f"\n## {title}")
    for key, value in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"- {key}: {value}")


def cross_tab(rows, left, right):
    left_values = sorted({r[left] for r in rows})
    right_values = sorted({r[right] for r in rows})
    table = defaultdict(Counter)
    for row in rows:
        table[row[left]][row[right]] += 1
    print(f"\n## Cross-tab: {left} x {right}")
    print("| " + left + " | " + " | ".join(right_values) + " |")
    print("|" + "---|" * (len(right_values) + 1))
    for lv in left_values:
        cells = [str(table[lv][rv]) for rv in right_values]
        print("| " + lv + " | " + " | ".join(cells) + " |")


def report(papers, excluded, survey):

    print("# May 4, 2026 survey statistics" if survey else "# Living catalog statistics")
    print(f"\nRetained entries: {len(papers)}")
    print(f"Excluded decisions: {len(excluded)}")
    if survey:
        print(f"Audited records: {len(papers) + len(excluded)}")
    else:
        print("\nThe exclusions belong to the May survey. See [the version guide](../papers/README.md).")

    for field in [
        "category",
        "is_rl",
        "reward_type",
        "credit_granularity",
        "orchestration_form",
        "scenario",
        "is_core",
        "verified",
    ]:
        print_counter(field, [r[field] for r in papers])

    cross_tab(papers, "reward_type", "credit_granularity")
    cross_tab(papers, "orchestration_form", "credit_granularity")
    cross_tab(papers, "category", "verified")

    print_counter("excluded_stage", [r["stage"] for r in excluded])
    print_counter("excluded_source", [r["source"] for r in excluded])
    print_counter("excluded_query_family", [r["query_family"] for r in excluded])


def validate(rows, readme):
    fields = readme.split("## Taxonomy Fields\n")[1].split("## Headline Counts")[0]
    header = fields.split("```text\n")[1].split("```")[0].replace("\n", "").split(",")
    vocabulary = {key: set(re.findall(r"`([^`]+)`", values))
                  for key, values in re.findall(r"^\| `(\w+)` \| (.+) \|$", fields, re.M)}
    if len(vocabulary) != 8 or not rows:
        raise ValueError("Expected eight controlled fields and a populated catalog")
    for i, row in enumerate(rows, 2):
        if list(row) != header or any(not row[k] for k in header if k not in ("notes", "arxiv_id")):
            raise ValueError(f"Malformed or incomplete CSV row {i}")
        for field, allowed in vocabulary.items():
            if row[field] not in allowed:
                raise ValueError(f"Row {i}: unknown {field} {row[field]}")
        if not all(url.strip().startswith("https://") for url in row["url"].split(";")):
            raise ValueError(f"Invalid URL in row {i}")
    for field in ("key", "arxiv_id", "url"):
        counts = Counter(r[field] for r in rows if r[field])
        if any(n > 1 for n in counts.values()):
            raise ValueError(f"Duplicate {field}")


def summary(rows, readme):
    def block(name, body, text):
        start = f"<!-- BEGIN CATALOG {name} -->"
        end = f"<!-- END CATALOG {name} -->"
        before, rest = text.split(start)
        _, after = rest.split(end)
        return f"{before}{start}\n{body}\n{end}{after}"

    total = f"**Living catalog · {len(rows)} entries** · [Current statistics](docs/STATS.md)"
    readme = block("TOTAL", total, readme)
    lines = ["| Field | Counts across the living catalog |", "|---|---|"]
    for key in ("category", "reward_type", "credit_granularity", "orchestration_form"):
        counts = Counter(r[key] for r in rows)
        values = " · ".join(f"`{k}` {n}" for k, n in counts.most_common())
        lines.append(f"| {key.replace('_', ' ').capitalize()} | {values} |")
    return block("STATS", "\n".join(lines), readme)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="check living statistics and README totals")
    group.add_argument("--write", action="store_true", help="update living statistics and README totals")
    group.add_argument("--survey", action="store_true", help="print the May survey counts")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    frozen = load_csv(ROOT / "papers/snapshots/2026-05-04.csv")
    excluded = load_csv(EXCLUDED)
    rows = load_csv(PAPERS)
    validate(rows, text)
    if len(frozen) != 84 or len(excluded) != 32 or not {r["key"] for r in frozen} <= {r["key"] for r in rows}:
        parser.error("May snapshot requires 84 retained keys and 32 excluded decisions")
    if not (args.check or args.write):
        report(frozen if args.survey else rows, excluded, args.survey)
        return
    output = io.StringIO()
    with redirect_stdout(output):
        report(rows, excluded, False)
    for path, content in [(ROOT / "docs/STATS.md", output.getvalue()), (readme, summary(rows, text))]:
        if args.write:
            path.write_text(content, encoding="utf-8")
        elif path.read_text(encoding="utf-8") != content:
            parser.error(f"{path.name} is stale. Run python scripts/generate_stats.py --write")


if __name__ == "__main__":
    main()
