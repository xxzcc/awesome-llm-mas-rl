# Living catalog statistics

Retained entries: 111
Excluded decisions: 32

The exclusions belong to the May survey. See [the version guide](../papers/README.md).

## category
- rl_method: 62
- benchmark: 23
- classical_marl: 10
- industry: 6
- survey: 6
- framework: 4

## is_rl
- yes: 71
- no: 30
- partial: 10

## reward_type
- NA: 37
- hybrid: 23
- shared: 14
- orchestration: 13
- verifier: 8
- debate: 6
- individual: 4
- process: 3
- role: 3

## credit_granularity
- NA: 40
- agent: 32
- role: 16
- orchestrator: 14
- turn: 6
- message: 2
- token: 1

## orchestration_form
- NA: 36
- centralized: 26
- hierarchical: 18
- debate: 12
- swarm: 9
- harness: 5
- planner_executor_critic: 5

## scenario
- general: 63
- math: 13
- tool_use: 11
- coding: 10
- research: 7
- web: 7

## is_core
- core: 78
- supporting: 27
- case: 6

## verified
- yes: 103
- partial: 8

## Cross-tab: reward_type x credit_granularity
| reward_type | NA | agent | message | orchestrator | role | token | turn |
|---|---|---|---|---|---|---|---|
| NA | 36 | 0 | 0 | 1 | 0 | 0 | 0 |
| debate | 0 | 4 | 1 | 0 | 1 | 0 | 0 |
| hybrid | 0 | 9 | 0 | 1 | 7 | 1 | 5 |
| individual | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| orchestration | 0 | 0 | 0 | 11 | 2 | 0 | 0 |
| process | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| role | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| shared | 0 | 12 | 1 | 0 | 1 | 0 | 0 |
| verifier | 4 | 2 | 0 | 0 | 2 | 0 | 0 |

## Cross-tab: orchestration_form x credit_granularity
| orchestration_form | NA | agent | message | orchestrator | role | token | turn |
|---|---|---|---|---|---|---|---|
| NA | 32 | 4 | 0 | 0 | 0 | 0 | 0 |
| centralized | 1 | 16 | 1 | 6 | 0 | 1 | 1 |
| debate | 1 | 6 | 1 | 0 | 2 | 0 | 2 |
| harness | 2 | 1 | 0 | 1 | 1 | 0 | 0 |
| hierarchical | 0 | 2 | 0 | 5 | 8 | 0 | 3 |
| planner_executor_critic | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| swarm | 4 | 3 | 0 | 2 | 0 | 0 | 0 |

## Cross-tab: category x verified
| category | partial | yes |
|---|---|---|
| benchmark | 0 | 23 |
| classical_marl | 0 | 10 |
| framework | 1 | 3 |
| industry | 0 | 6 |
| rl_method | 7 | 55 |
| survey | 0 | 6 |

## excluded_stage
- abstract_screen: 16
- full_text_screen: 9
- artifact_screen: 6
- duplicate_screen: 1

## excluded_source
- arXiv: 24
- company docs: 3
- OpenReview: 2
- ACL Anthology: 1
- GitHub/project page: 1
- company blog: 1

## excluded_query_family
- multi-agent LLM: 8
- benchmark: 3
- industrial agent system: 3
- orchestration: 3
- classical MARL: 2
- credit assignment: 2
- post-training: 2
- prompt injection: 2
- reinforcement learning: 2
- safety: 2
- tool use: 2
- agent swarm: 1
