# Artifact Protocol

This repository is a taxonomy artifact for a structured mapping review,
not a complete PRISMA systematic-review database.  The companion search
record is `docs/search_protocol_2026-04-26.md` (updated through
2026-05-04); the robustness check for
near-miss exclusions is `docs/audits/coverage_stress_test_2026-05-03.md`.

## Inclusion Rule

An entry is retained when it satisfies at least one condition:

- It trains or post-trains an LLM-based multi-agent system component.
- It documents an industrial system whose public interface constrains RL design.
- It provides a benchmark, safety case, critic/verifier method, or classical MARL primitive used by the survey taxonomy.

## Evidence Levels

The paper distinguishes evidence types:

- Peer-reviewed and arXiv methods support algorithmic claims.
- Company technical reports support disclosed training shapes and scale claims.
- Product documentation and blogs support deployment-shape, harness, and workflow claims unless they disclose training details.
- Engineering case studies support workflow and systems-pressure claims, not reproducible optimizer-level claims.

## Update Checklist

Follow the [contribution checklist](../CONTRIBUTING.md) to update the living catalog, regenerate the statistics and verify the offline page. The May review uses the [frozen input](../papers/snapshots/2026-05-04.csv) and `python scripts/generate_stats.py --survey`.
