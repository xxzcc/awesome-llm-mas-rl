# Paper-Pool Statistics Snapshot

Generated from `papers/papers.csv` and `papers/excluded.csv` with:

```bash
python scripts/generate_stats.py
```

## Headline Counts

- Retained entries: 111
- Excluded decisions: 32
- Audited records: 143

## Retained Category Counts

- `rl_method`: 62
- `benchmark`: 23
- `classical_marl`: 10
- `industry`: 6
- `survey`: 6
- `framework`: 4

## Reward Type Counts

- `NA`: 37
- `hybrid`: 23
- `shared`: 14
- `orchestration`: 13
- `verifier`: 8
- `debate`: 6
- `individual`: 4
- `process`: 3
- `role`: 3

## Credit Granularity Counts

- `NA`: 40
- `agent`: 32
- `role`: 16
- `orchestrator`: 14
- `turn`: 6
- `message`: 2
- `token`: 1

## Reward Type x Credit Granularity

| reward_type | NA | agent | message | orchestrator | role | token | turn |
|---|---:|---:|---:|---:|---:|---:|---:|
| NA | 36 | 0 | 0 | 1 | 0 | 0 | 0 |
| debate | 0 | 4 | 1 | 0 | 1 | 0 | 0 |
| hybrid | 0 | 9 | 0 | 1 | 7 | 1 | 5 |
| individual | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| orchestration | 0 | 0 | 0 | 11 | 2 | 0 | 0 |
| process | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| role | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| shared | 0 | 12 | 1 | 0 | 1 | 0 | 0 |
| verifier | 4 | 2 | 0 | 0 | 2 | 0 | 0 |

## Orchestration Form x Credit Granularity

| orchestration_form | NA | agent | message | orchestrator | role | token | turn |
|---|---:|---:|---:|---:|---:|---:|---:|
| NA | 32 | 4 | 0 | 0 | 0 | 0 | 0 |
| centralized | 1 | 16 | 1 | 6 | 0 | 1 | 1 |
| debate | 1 | 6 | 1 | 0 | 2 | 0 | 2 |
| harness | 2 | 1 | 0 | 1 | 1 | 0 | 0 |
| hierarchical | 0 | 2 | 0 | 5 | 8 | 0 | 3 |
| planner_executor_critic | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| swarm | 4 | 3 | 0 | 2 | 0 | 0 | 0 |
