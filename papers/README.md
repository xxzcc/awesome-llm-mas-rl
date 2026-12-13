# Paper Pool

This directory contains the retained paper pool and screening-decision log for the LLM-MAS RL survey artifact.

## Files

- `papers.csv` contains the living catalog with taxonomy tags.
- [May snapshot](snapshots/2026-05-04.csv) preserves the 84 rows from [the historical checkout](https://github.com/xxzcc/awesome-llm-mas-rl/blob/a14d8de1d2caeea62db12d56978322cf824850a0/papers/papers.csv). Join by `key` and run `python scripts/generate_stats.py --survey` from the repository root to reproduce its counts.
- `excluded.csv`: 32 screened-but-excluded records with decision notes.
- `papers.bib`: BibTeX database used by the manuscript.

The [stopping follow-up](stopping.csv) joins on `key`. Its six labels are scoped to [this dated review](../docs/stopping.md). Unlisted papers are unassessed by this follow-up.

## Schema

`papers.csv` uses one header row and the following fields:

```text
key,title,first_author,affiliation,year,arxiv_id,venue,url,
category,is_rl,reward_type,credit_granularity,orchestration_form,
scenario,is_core,one_liner,verified,notes
```

The corpus is curated and taxonomy-oriented. It is not a full PRISMA-style systematic-review export. The visible paper list in the top-level README is generated from this CSV with `python scripts/generate_readme_papers.py`.
