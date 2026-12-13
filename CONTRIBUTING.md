# Contributing to the research catalog

Start with [the inclusion rules](docs/artifact_protocol.md) and search [the current CSV](papers/papers.csv) by arXiv ID or title. For a suggestion, open an issue with the paper link, version, proposed tags and one passage supporting the decision.

For a pull request, add a unique stable key, update the bibliography and explain what the paper trains, who receives the signal and where the evidence appears. Use the [controlled vocabulary](README.md#taxonomy-fields). Keep historical evidence tied to its [May data](papers/snapshots/2026-05-04.csv) and original exclusion log. New findings belong in a dated follow-up.

Run from the repository root with Python 3.9 or newer.

```sh
python3 scripts/generate_readme_papers.py
python3 scripts/generate_stats.py --write
python3 scripts/build_explorer.py
python3 scripts/generate_readme_papers.py --check
python3 scripts/generate_stats.py --check
python3 scripts/build_explorer.py --check
python3 trace-schema/validate_trace.py
python3 -m unittest discover -s tests
```

Review the generated diff, including counts. For trace changes, provide a small synthetic example and a failing test for the constraint you changed.
