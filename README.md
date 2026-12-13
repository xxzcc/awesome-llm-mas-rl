# Awesome LLM-MAS RL

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC0 + MIT](https://img.shields.io/badge/license-CC0%20%2B%20MIT-blue.svg)](LICENSE)

[![arXiv](https://img.shields.io/badge/arXiv-2605.02801-b31b1b.svg)](https://arxiv.org/abs/2605.02801)

**How do LLM teams learn whom to call, what to communicate and when to stop?** Explore reinforcement learning and post-training across agent teams, orchestration and evaluation.

[Survey paper](https://arxiv.org/abs/2605.02801v1) · [Search offline](docs/index.html) · [CSV](papers/papers.csv) · [BibTeX](papers/papers.bib) · [Contribute](CONTRIBUTING.md)

| Start with a question | Resource |
|---|---|
| How should I organize a team? | [Six topologies](#topology-cheat-sheet) and [reward families](#reward-families) |
| How do I assign a shared reward? | [Credit units](#survey-maps) and the [credit assignment catalog](https://github.com/xxzcc/Awesome-Credit-Assignment-in-LLM-RL) |
| Can a team learn to stop early? | [December evidence review](docs/stopping.md) covering IAPO, MAGIC, ASPO and three other methods |
| How can I log and check an agent run? | [Example trace](trace-schema/example_trace.json) and [validator](trace-schema/README.md) |

## Repository Status

<!-- BEGIN CATALOG TOTAL -->
**Living catalog · 111 entries** · [Current statistics](docs/STATS.md)
<!-- END CATALOG TOTAL -->

**Survey snapshot · May 4, 2026** · [84 retained entries](papers/snapshots/2026-05-04.csv) and [32 exclusions](papers/excluded.csv). The [survey conclusions](docs/claim_ledger.md) apply to this version. The living catalog includes these entries.

**December update** · The original survey found no explicit RL training for stopping. [IAPO now provides evidence](docs/stopping.md) for learned early submission during team execution. Graph construction and branch termination are tracked separately.

Open `docs/index.html` from a downloaded checkout for offline filtering and export.

## Table of Contents

- [Survey Maps](#survey-maps)
- [Core Tables](#core-tables)
- [Papers by Taxonomy](#papers-by-taxonomy)
- [Artifact Files](#artifact-files)
- [Quick Start](#quick-start)
- [Taxonomy Fields](#taxonomy-fields)
- [Headline Counts](#headline-counts)
- [Orchestration Trace Schema](#orchestration-trace-schema)
- [Update Policy](#update-policy)
- [Citation](#citation)

## Survey Maps

These diagrams describe the May survey. See [later stopping evidence](docs/stopping.md) for O5.

<p align="center">
  <img src="assets/topologies.svg" alt="Six recurring LLM-MAS topologies" width="880">
</p>

<p align="center">
  <img src="assets/credit_hierarchy.svg" alt="Eight credit-bearing units in LLM-MAS RL" width="880">
</p>

<p align="center">
  <img src="assets/orchestration_subdecisions.svg" alt="Five orchestration sub-decisions from O1 to O5" width="880">
</p>

## Core Tables

### Topology Cheat Sheet

| Topology | Defining feature | Representative entries |
| --- | --- | --- |
| Centralized orchestrator + sub-agents | One orchestrator dispatches tasks to sub-agents and aggregates results | Kimi Agent Swarm, M-GRPO, Puppeteer, WideSeek-R1 |
| Planner-executor-critic | Specialized roles with a critic feedback loop | MALT, MATPO, MAE |
| Debate / committee | Multiple agents argue and a resolver decides | Debate-as-Reward, LatentMAS |
| Parallel swarm | Many near-homogeneous agents run concurrently, then aggregate | Kimi PARL, parallel Claudes |
| Hierarchical agents | Multi-level spawning across agent layers | HALO, AgentSpawn, DEPART, LAMO |
| Managed / harness-based | A harness wraps model, tools, prompts, and execution | OpenAI Codex, Claude Code, Agent Lightning |

### Reward Families

| ID | Family | Typical credit unit | Representative entries |
| --- | --- | --- | --- |
| R1 | Shared team / outcome | team | MAGRPO, MAPoRL, Dr. MAS |
| R2 | Individual agent | agent | MARFT, Context-Folding |
| R3 | Role-specific | role | MALT, MATPO, LAMO, DEPART |
| R4 | Process reward | step / turn | MALT role-PRM, MarsRL |
| R5 | Tool-use reward | tool call | MATPO, Agent Lightning |
| R6 | Debate / verifier | message / turn | Debate-as-Reward, MAE, MAGIC |
| R7 | Orchestration reward | orchestrator decision | Kimi PARL, Puppeteer, ParaManager |
| R8 | Hybrid local-global | mixed | SHARP, M-GRPO, HERA, LangMARL |

### Benchmark Gap

The May survey used four evaluation dimensions. E1 measures task success, E2 parallelism efficiency, E3 collaboration quality and E4 protocol overhead, including safety costs.

| Domain | Cited examples | MAS-native status | Measures |
| --- | --- | --- | --- |
| Coding | SWE-Bench, ArtifactsBench, CodeCriticBench | No | E1 only |
| Web / browser | WebArena, BrowseComp | No | E1 only |
| Research / search | GAIA | No | E1; occasional cost |
| Tool use | ToolBench, tau-bench, MTU-Bench | Partial | E1 + partial tool/cost signals |
| Long-horizon OS | OSWorld | No | E1 + partial wall-clock |
| MAS-oriented | MultiAgentBench, TAMAS; reported internal Kimi Swarm Bench | Partial / closed | Open entries cover subsets; no open benchmark covers E1-E4 jointly |

## Papers by Taxonomy

<!-- BEGIN GENERATED PAPER LIST -->
This section is generated from `papers/papers.csv` by `python scripts/generate_readme_papers.py`. Edit the CSV, not this block.

Retained corpus: **111 entries**.

### RL and Post-Training Methods (62)

1. **LLM Collaboration With Multi-Agent Reinforcement Learning** (2025) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Shuo Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2508.04652) -- Models LLM collaboration as cooperative MARL; proposes MAGRPO.

2. **MARFT: Multi-Agent Reinforcement Fine-Tuning** (2025) `RL` `reward: hybrid` `credit: agent` `orchestration: centralized` `core`

   *First author: Junwei Liao; venue: arXiv (ICLR 2026 submitted).* [[Paper]](https://arxiv.org/abs/2504.16129) -- First systematic LaMAS RFT paradigm.

3. **Multi-Agent Deep Research: Training Multi-Agent Systems with M-GRPO** (2025) `RL` `reward: hybrid` `credit: role` `orchestration: hierarchical` `scenario: research` `core`

   *First author: Haoyang Hong; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2511.13288) -- Hierarchical GRPO; decoupled planner/sub-agent training.

4. **Dr. MAS: Stable Reinforcement Learning for Multi-Agent LLM Systems** (2026) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Lang Feng; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.08847) -- Diagnoses GRPO instability in MAS; agent-wise normalization.

5. **The Trace Is the State: Exact Credit Assignment for LLM Agent Teams** (2026) `RL` `reward: shared` `credit: message` `orchestration: centralized` `core`

   *First author: Yanjun Chen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2603.06859v4) -- C3 substitutes one message and reruns downstream decisions to estimate its terminal contribution.

6. **Who Deserves the Reward? SHARP: Shapley Credit-based Optimization for Multi-Agent System** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: hierarchical` `scenario: tool_use` `core`

   *First author: Yanming Li; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.08335) -- Shapley-value-based hierarchical credit assignment.

7. **Debate as Reward: A Multi-Agent Reward System for Scientific Ideation via RL Post-Training** (2026) `RL` `reward: debate` `credit: message` `orchestration: debate` `scenario: research` `core`

   *First author: Moein Salimi; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2604.16723) -- Multi-agent debate as reward signal for scientific ideation.

8. **Multi-Agent Tool-Integrated Policy Optimization** (2025) `RL` `reward: role` `credit: role` `orchestration: planner_executor_critic` `scenario: tool_use` `core`

   *First author: Zhanfeng Mo; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2510.04678) -- Single-LLM dual-role (planner+worker) tool-integrated PO.

9. **Multi-Agent Collaboration via Evolving Orchestration** (2025) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `core`

   *First author: Yufan Dang; venue: NeurIPS 2025.* [[Paper]](https://arxiv.org/abs/2505.19591) -- Puppeteer central orchestrator; RL-learned dynamic conducting.

10. **HALO: Hierarchical Autonomous Logic-Oriented Orchestration for Multi-Agent LLM Systems** (2025) `partial RL` `reward: orchestration` `credit: role` `orchestration: hierarchical` `supporting`

   *First author: Zhipeng Hou; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2505.13516) -- Three-layer hierarchical MAS with MCTS-based search.

11. **Small Model as Master Orchestrator: Learning Unified Agent-Tool Orchestration with Parallel Subtask Decomposition** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `core`

   *First author: Wenzhen Yuan; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2604.17009) -- Lightweight orchestrator unifies agent-tool action space.

12. **MarsRL: Advancing Multi-Agent Reasoning System via Reinforcement Learning with Agentic Pipeline Parallelism** (2025) `RL` `reward: hybrid` `credit: turn` `orchestration: hierarchical` `scenario: math` `core`

   *First author: Shulin Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2511.11373) -- Agentic pipeline-parallel RL for multi-reasoning agents.

13. **MALT: Improving Reasoning with Multi-Agent LLM Training** (2024) `RL` `reward: role` `credit: role` `orchestration: planner_executor_critic` `scenario: math` `core`

   *First author: Sumeet Ramesh Motwani; venue: COLM 2025.* [[Paper]](https://arxiv.org/abs/2412.01928) -- Multi-role generator-verifier-refiner training with role-PRM.

14. **MAPoRL: Multi-Agent Post-Co-Training for Collaborative Large Language Models with Reinforcement Learning** (2025) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Chanwoo Park; venue: ACL 2025.* [[Paper]](https://arxiv.org/abs/2502.18439) -- First post-training RL paradigm explicitly training collaboration.

15. **Latent Collaboration in Multi-Agent Systems** (2025) `orchestration: debate` `supporting`

   *First author: Jiaru Zou; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2511.20639) -- Training-free latent-space MAS communication; +14.6% gain.

16. **Multi-Agent Evolve: LLM Self-Improve through Co-evolution** (2025) `RL` `reward: verifier` `credit: role` `orchestration: planner_executor_critic` `supporting`

   *First author: Yixing Chen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2510.23595) -- Proposer-Solver-Judge tri-role co-evolution self-improvement.

17. **Experience as a Compass: Multi-agent RAG with Evolving Orchestration and Agent Prompts** (2026) `partial RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `scenario: research` `supporting`

   *First author: Sha Li; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2604.00901) -- Experience-evolving orchestration policy and agent prompts for MAS-RAG.

18. **AgentSpawn: Adaptive Multi-Agent Collaboration Through Dynamic Spawning for Long-Horizon Code Generation** (2026) `partial RL` `reward: orchestration` `credit: orchestrator` `orchestration: swarm` `scenario: coding` `supporting`

   *First author: Igor Costa; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.07072) -- Runtime dynamic spawn + memory transfer for long-horizon code.

19. **Scaling Long-Horizon LLM Agent via Context-Folding** (2025) `RL` `reward: hybrid` `credit: turn` `orchestration: hierarchical` `scenario: coding` `core`

   *First author: Weiwei Sun; venue: arXiv (ICLR 2026 submitted).* [[Paper]](https://arxiv.org/abs/2510.11967) -- Agent-managed context folding for long-horizon trajectories.

20. **Proximal Policy Optimization Algorithms** (2017) `RL` `core`

   *First author: John Schulman; venue: arXiv.* [[Paper]](https://arxiv.org/abs/1707.06347) -- PPO; clipped surrogate objective; foundation for all LLM-RL methods.

21. **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** (2024) `RL` `scenario: math` `core`

   *First author: Zhihong Shao; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2402.03300) -- Introduces GRPO (Group Relative Policy Optimization).

22. **Training Language Models to Follow Instructions with Human Feedback** (2022) `RL` `core`

   *First author: Long Ouyang; venue: NeurIPS 2022.* [[Paper]](https://arxiv.org/abs/2203.02155) -- InstructGPT; canonical RLHF three-stage pipeline.

23. **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning** (2025) `RL` `reward: verifier` `scenario: math` `core`

   *First author: DeepSeek-AI; venue: Nature 2025.* [[Paper]](https://arxiv.org/abs/2501.12948) -- Rule-based RL unlocks long-CoT reasoning; R1 & R1-Zero.

24. **ReAct: Synergizing Reasoning and Acting in Language Models** (2023) `scenario: tool_use` `core`

   *First author: Shunyu Yao; venue: ICLR 2023.* [[Paper]](https://arxiv.org/abs/2210.03629) -- Interleaved reasoning+acting; agentic origin.

25. **CriticLean: Critic-Guided Reinforcement Learning for Mathematical Formalization** (2025) `RL` `reward: verifier` `scenario: math` `supporting`

   *First author: Zhongyuan Peng; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2507.06181) -- RL-trained critic scores Lean 4 formalizations; instance of verifier-as-reward.

26. **ReMA: Learning to Meta-Think for LLMs with Multi-agent Reinforcement Learning** (2025) `RL` `reward: hybrid` `credit: role` `orchestration: hierarchical` `scenario: math` `core` `verified: partial`

   *First author: Ziyu Wan; venue: NeurIPS 2025.* [[Paper]](https://openreview.net/forum?id=ur295YVtmt) -- Reinforced meta-thinking agents with high-level meta-thinking and low-level reasoning agents.

27. **Advancing Language Multi-Agent Learning with Credit Re-Assignment for Interactive Environment Generalization** (2025) `RL` `reward: process` `credit: agent` `orchestration: centralized` `scenario: web` `core` `verified: partial`

   *First author: Zhitao He; venue: COLM 2025.* [[Paper]](https://openreview.net/forum?id=SoEmgM1ioC) -- CollabUIAgents uses multi-agent credit re-assignment for interactive UI/web environments.

28. **CoMAS: Co-Evolving Multi-Agent Systems via Interaction Rewards** (2026) `RL` `reward: debate` `credit: agent` `orchestration: debate` `core` `verified: partial`

   *First author: Xiangyuan Xue; venue: ICLR 2026.* [[Paper]](https://openreview.net/forum?id=ihwAzktmWc) -- Co-evolving agents learn from interaction-derived rewards without external supervision.

29. **OWL: Optimized Workforce Learning for General Multi-Agent Assistance in Real-World Task Automation** (2025) `RL` `reward: hybrid` `credit: orchestrator` `orchestration: hierarchical` `scenario: research` `core` `verified: partial`

   *First author: Mengkang Hu; venue: NeurIPS 2025.* [[Paper]](https://openreview.net/forum?id=MBJ46gd1CT) -- Optimized Workforce Learning trains a domain-agnostic planner for modular multi-agent assistance.

30. **Multiagent Finetuning: Self Improvement with Diverse Reasoning Chains** (2025) `partial RL` `reward: debate` `credit: agent` `orchestration: debate` `scenario: math` `supporting` `verified: partial`

   *First author: Vighnesh Subramaniam; venue: ICLR 2025.* [[Project]](https://llm-multiagent-ft.github.io/) -- Finetunes a multiagent society using interaction-generated diverse reasoning chains.

31. **Learning to Deliberate: Meta-policy Collaboration for Agentic LLMs with Multi-agent Reinforcement Learning** (2025) `RL` `reward: hybrid` `credit: turn` `orchestration: debate` `scenario: math` `core`

   *First author: Wei Yang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2509.03817) -- MPDF learns decentralized meta-cognitive actions Persist Refine Concede with SoftRankPO.

32. **Learning Decentralized LLM Collaboration with Multi-Agent Actor Critic** (2026) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Shuo Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2601.21972) -- Multi-agent actor-critic methods for decentralized LLM collaboration.

33. **WideSeek-R1: Exploring Width Scaling for Broad Information Seeking via Multi-Agent Reinforcement Learning** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: hierarchical` `scenario: research` `core`

   *First author: Zelai Xu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.04634) -- Lead-agent/subagent MARL for broad information seeking and width scaling.

34. **MAGIC: A Co-Evolving Attacker-Defender Adversarial Game for Robust LLM Safety** (2026) `RL` `reward: debate` `credit: agent` `orchestration: debate` `core`

   *First author: Xiaoyu Wen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.01539) -- Multi-turn attacker-defender MARL for robust LLM safety.

35. **MARTI-MARS2: Scaling Multi-Agent Self-Search via Reinforcement Learning for Code Generation** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: hierarchical` `scenario: coding` `core`

   *First author: Shijie Wang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2602.07848) -- Multi-agent reinforced training and self-search scaling for code generation.

36. **SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning** (2026) `RL` `reward: hybrid` `credit: role` `orchestration: debate` `core`

   *First author: Bo Liu; venue: ICLR 2026.* [[Paper]](https://openreview.net/forum?id=7Yayy5fNLg) -- Online multi-turn multi-agent self-play with role-conditioned advantage estimation.

37. **MARSHAL: Incentivizing Multi-Agent Reasoning via Self-Play with Strategic LLMs** (2026) `RL` `reward: hybrid` `credit: turn` `orchestration: debate` `core`

   *First author: Huining Yuan; venue: ICLR 2026.* [[Paper]](https://openreview.net/forum?id=GCd5v3ehmr) -- Strategic-game self-play with turn-level advantage estimation and agent-wise normalization.

38. **DEPART: Hierarchical Multi-Agent System for Multi-Turn Interaction** (2026) `RL` `reward: hybrid` `credit: role` `orchestration: hierarchical` `scenario: web` `core` `verified: partial`

   *First author: Hao-Lun Hsu; venue: OpenReview (ICLR 2026 submission).* [[Paper]](https://openreview.net/forum?id=Q4Nk6PlZYH) -- HIMPO alternates planner and executor optimization with dense role rewards.

39. **Agent Q-Mix: Selecting the Right Action for LLM Multi-Agent Systems through Reinforcement Learning** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: centralized` `core`

   *First author: Eric Hanchen Jiang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2604.00344) -- QMIX-style CTDE learns decentralized communication/topology decisions.

40. **LangMARL: Natural Language Multi-Agent Reinforcement Learning** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: centralized` `core`

   *First author: Huaiyuan Yao; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2604.00722) -- Agent-level language credit assignment and policy-gradient evolution.

41. **Towards Scalable Lightweight GUI Agents via Multi-role Orchestration** (2026) `RL` `reward: role` `credit: role` `orchestration: hierarchical` `scenario: web` `core`

   *First author: Ziwei Wang; venue: ACL Findings 2026.* [[Paper]](https://arxiv.org/abs/2604.13488) -- Lightweight GUI agent with multi-role orchestration and cooperative-exploration RL.

42. **SAGE: Multi-Agent Self-Evolution for LLM Reasoning** (2026) `RL` `reward: verifier` `credit: role` `orchestration: planner_executor_critic` `scenario: math` `core` `verified: partial`

   *First author: Anonymous; venue: ACL ARR 2026 January Submission.* [[Paper]](https://openreview.net/forum?id=7sOeRzBzjB) -- Challenger-planner-solver-critic co-evolution with verifier-grounded filtering.

43. **NeuroMAS: Multi-Agent Systems as Neural Networks with Joint Reinforcement Learning** (2026) `RL` `reward: shared` `credit: agent` `core`

   *First author: Haoran Lu; venue: The First Conference on Statistics and Trustworthy AI for Cross (X)-Domain Acceleration (STAI-X 2026), Paper Award Honorable Mention.* [[Paper]](https://arxiv.org/abs/2605.16757) -- Role-free LoRA-adapted agent nodes in a layered text-passing network trained jointly with REINFORCE from a shared terminal reward.

44. **MultiAgent-OPD: End-to-End Training of Hierarchical Multi-Agent Systems with On-Policy Distillation** (2026) `RL` `reward: hybrid` `credit: role` `orchestration: hierarchical` `scenario: research` `core`

   *First author: Yuhan Sun; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2610.23234) -- Trains a shared Leader–Searcher–Answerer policy with token-level on-policy distillation for Searchers and outcome RL for the other roles.

45. **Turning Multi-Agent Communication into Token-Level Credit with On Policy Self Distillation** (2026) `RL` `reward: hybrid` `credit: token` `orchestration: centralized` `scenario: math` `core`

   *First author: Zixu Wang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2611.16206) -- Converts downstream multi-agent communication facts into per-agent token-level credit via on-policy self-distillation with leave-one-out filtering alongside GRPO.

46. **Improving LLM Collaboration via Multi-Agent Preference Learning** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: centralized` `core`

   *First author: Shuo Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2609.32827) -- Formulates centralized and decentralized multi-agent preference learning (MAPL) for LLM collaboration without explicit scalar reward functions.

47. **MADA-RL: Multi-Agent Debate-Aware Reinforcement Learning for Parameter-Efficient Reasoning in Compact Models** (2026) `RL` `reward: debate` `credit: role` `orchestration: debate` `scenario: math` `core`

   *First author: Martino M. L. Pulici; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2607.18006) -- Specializes compact LLMs (<=4B) into LoRA generator and critic roles with a counterfactual critic advantage relative to the generator ensemble.

48. **Belief-Conditioned Multi-Agent Actor Critic for Decentralized LLM Collaboration** (2026) `RL` `reward: shared` `credit: agent` `orchestration: swarm` `scenario: tool_use` `core`

   *First author: Tianle Chen; venue: NeurIPS 2026 Workshop PTA.* [[Paper]](https://arxiv.org/abs/2610.35398) -- Maintains contextual beliefs over communication traces for decentralized multi-agent actor-critic LLM collaboration without fixed workflows.

49. **Harness-RL: Black-Box Reinforcement Learning with Action-Args Decoupling for Central-Agent Multi-Agent Harnesses** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: harness` `scenario: tool_use` `core`

   *First author: Xinke Jiang; venue: PCC 2026.* [[Paper]](https://arxiv.org/abs/2608.29641) -- Decouples action labels from argument generation and handles branched multi-agent harness sessions for central-agent RL.

50. **Learning Multi-Agent Orchestration:Higher-Order Interactions in Policy Improvement** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `core`

   *First author: Kaixuan Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2611.07495) -- Models higher-order interactions across sequential orchestrator decisions rather than assuming independent per-decision advantages.

51. **COLLATOR: Compositional Multi-Agent Orchestration with Counterfactual Reinforcement Learning** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: hierarchical` `core`

   *First author: Xudong Chen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2605.14483) -- Jointly optimizes role design, capacity assignment, and dependency structure via counterfactual RL for local orchestration credit.

52. **RoleFlow: Self-Evolving Multi-Role Agentic Collaboration via Structural Adaptation** (2026) `RL` `reward: orchestration` `credit: role` `orchestration: hierarchical` `core`

   *First author: Yi Ge; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2610.30429) -- Adapts multi-role collaboration graphs via atomic structural edits trained with Single-Edit Counterfactual Policy Optimization (SECPO).

53. **MAGIC: Mixed-Granularity Agent Graphs via Incremental Construction with Dense-Reward Reinforcement Learning** (2026) `RL` `reward: process` `credit: orchestrator` `orchestration: hierarchical` `core`

   *First author: Kairui Yang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2609.26667) -- Incrementally constructs mixed-granularity agent collaboration graphs using dense-reward RL across subtask roles.

54. **Multi-Agent System Search via Active Substructure-aware Policy Optimization** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `core`

   *First author: Beicheng Xu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2609.32430) -- Learns query-specific multi-agent system search policies with active query selection and substructure-aware credit assignment (ASPO).

55. **EvoRouter: Cost-Efficient Multi-Agent Routing via Insight-Guided On-Policy Distillation** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: centralized` `scenario: web` `core`

   *First author: Yitao Xiao; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2610.35690) -- Optimizes cost-efficient multi-agent configuration and routing via insight-guided on-policy distillation over trajectory feedback.

56. **When Does Multi-Agent RL Improve LLM Workflows? Workflow, Scale, and Policy-Sharing Tradeoffs** (2026) `RL` `reward: shared` `credit: role` `orchestration: hierarchical` `scenario: math` `core`

   *First author: Yifan Zeng; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2605.24202) -- Empirical study comparing shared-policy vs. isolated-policy GRPO across Eval-Opt, Voting, and Orch-Workers LLM workflows against single-agent RL.

57. **Co-RL: Unsupervised Reasoning Emerges from Diverse Cohort in Multi-agent RL** (2026) `RL` `reward: shared` `credit: agent` `orchestration: swarm` `core`

   *First author: Yunhao Yang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2608.17253) -- Elicits unsupervised reasoning from a diverse multi-agent cohort via MARL without ground-truth labels while avoiding self-reward collapse.

58. **SynCo: Data Synthesis Co-Training for Self-Evolving LLMs via Multi-Agent Reinforcement Learning** (2026) `RL` `reward: hybrid` `credit: role` `orchestration: planner_executor_critic` `core`

   *First author: Wei Yang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2610.11345) -- Co-trains task synthesis and solver policies via multi-agent RL so training data evolves alongside agent capability.

59. **PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence** (2026) `RL` `reward: verifier` `credit: agent` `orchestration: debate` `core`

   *First author: Haochen Luo; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2611.34215) -- Mitigates emergent long-horizon mutual-verification collusion among LLM agents using multi-agent RL from verified evidence (PROVE).

60. **When Agents Collude: Weak-to-Strong On-Policy Distillation for Mitigating Strategic Deception in Multi-Agent Systems** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: swarm` `core`

   *First author: Eric Onyame; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2610.33011) -- Studies coordinated strategic deception across sequential and decentralized LLM teams and applies weak-to-strong on-policy distillation to mitigate collusion.

61. **Safe Equilibrium Policy Optimization for Strategic Agent Policies** (2026) `RL` `reward: hybrid` `credit: agent` `orchestration: debate` `core`

   *First author: Karthika Arumugam; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2605.30854) -- Augments GRPO payoff rewards with explicit penalties for opponent exploitability, collusion risk, and externality cost in multi-agent strategic games.

62. **Debate Training Reduces Reward Hacking in RLAIF** (2026) `RL` `reward: debate` `credit: agent` `orchestration: debate` `scenario: math` `core`

   *First author: Zachary Kenton; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2608.17776) -- Trains generator-critic LLM policies via adversarial two-player debate RL under a weak AI judge, reducing reward hacking compared to standard RLAIF.

### Frameworks and Systems (4)

1. **Agent Lightning: Train ANY AI Agents with Reinforcement Learning** (2025) `RL` `reward: hybrid` `credit: agent` `orchestration: harness` `core`

   *First author: Xufang Luo; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2508.03680) -- Generic RL training framework decoupling execution and training.

2. **SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning** (2025) `partial RL` `reward: process` `credit: turn` `orchestration: hierarchical` `supporting` `verified: partial`

   *First author: Wanjia Zhao; venue: NeurIPS 2025.* [[Paper]](https://openreview.net/forum?id=IDSTtDw4Cs) -- Self-improving MAS builds and refines an experience library from successful reasoning trajectories.

3. **MAS-Zero: Designing Multi-Agent Systems with Zero Supervision** (2025) `credit: orchestrator` `orchestration: hierarchical` `supporting`

   *First author: Zixuan Ke; venue: arXiv.* [[Project]](https://mas-design.github.io/) -- Inference-time self-evolved MAS design through meta-level design feedback and verification.

4. **UnityMAS-O: A General RL Optimization Framework for LLM-Based Multi-Agent Systems** (2026) `RL` `reward: hybrid` `credit: role` `orchestration: harness` `core`

   *First author: Yiqun Chen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2605.26646) -- General RL optimization framework treating full user-defined LLM multi-agent workflows as the optimization unit with role-specific credit and configurable parameter sharing.

### Benchmarks and Evaluation (23)

1. **TAMAS: Benchmarking Adversarial Risks in Multi-Agent LLM Systems** (2025) `supporting`

   *First author: Ishan Kavathekar; venue: ICML 2025 MAS Workshop.* [[Paper]](https://arxiv.org/abs/2511.05269) -- First adversarial robustness benchmark for MAS.

2. **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** (2024) `scenario: coding` `core`

   *First author: Carlos E. Jimenez; venue: ICLR 2024.* [[Paper]](https://arxiv.org/abs/2310.06770) -- Benchmark of 2294 real GitHub issues from 12 Python repos.

3. **WebArena: A Realistic Web Environment for Building Autonomous Agents** (2024) `scenario: web` `core`

   *First author: Shuyan Zhou; venue: ICLR 2024.* [[Paper]](https://arxiv.org/abs/2307.13854) -- Self-hostable realistic web environment across e-commerce/forum/gitea/wiki.

4. **GAIA: a benchmark for General AI Assistants** (2023) `core`

   *First author: Gr\'{e}goire Mialon; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2311.12983) -- 466 real-world questions easy for humans hard for LLMs; tool-use heavy.

5. **BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents** (2025) `scenario: web` `core`

   *First author: Jason Wei; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2504.12516) -- 1266 hard-to-find browsing questions; stress-tests persistent web navigation.

6. **ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs** (2023) `scenario: tool_use` `core`

   *First author: Yujia Qin; venue: ICLR 2024 Spotlight.* [[Paper]](https://arxiv.org/abs/2307.16789) -- ToolBench dataset + ToolLLaMA; 16k+ RapidAPI tools.

7. **tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** (2024) `scenario: tool_use` `core`

   *First author: Shunyu Yao; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2406.12045) -- Agent-user-tool interaction under domain-specific policies (retail/airline).

8. **OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments** (2024) `core`

   *First author: Tianbao Xie; venue: NeurIPS 2024 D&B.* [[Paper]](https://arxiv.org/abs/2404.07972) -- 369 real-computer tasks across Ubuntu/Windows/macOS for multimodal agents.

9. **MultiAgentBench: Evaluating the Collaboration and Competition of LLM Agents** (2025) `core`

   *First author: Kunlun Zhu; venue: ACL 2025.* [[Paper]](https://arxiv.org/abs/2503.01935) -- Benchmark + MARBLE framework for LLM-MAS collab/competition.

10. **AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents** (2024) `scenario: tool_use` `supporting`

   *First author: Edoardo Debenedetti; venue: NeurIPS 2024 D&B.* [[Paper]](https://arxiv.org/abs/2406.13352) -- 97 tasks + 629 security cases for prompt-injection eval on tool-using agents.

11. **Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection** (2023) `supporting`

   *First author: Kai Greshake; venue: ACM AISec 2023.* [[Paper]](https://arxiv.org/abs/2302.12173) -- Foundational paper on indirect prompt injection.

12. **InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents** (2024) `scenario: tool_use` `supporting`

   *First author: Qiusi Zhan; venue: Findings of ACL 2024.* [[Paper]](https://arxiv.org/abs/2403.02691) -- 1054 IPI test cases against tool-integrated agents.

13. **Agents Under Siege: Breaking Pragmatic Multi-Agent LLM Systems with Optimized Prompt Attacks** (2025) `supporting`

   *First author: Rana Muhammad Shahroz Khan; venue: ACL 2025.* [[Paper]](https://aclanthology.org/2025.acl-long.476/) -- Permutation-invariant attack on multi-agent topologies under bandwidth/latency constraints.

14. **A Troublemaker with Contagious Jailbreak Makes Chaos in Honest Towns** (2025) `supporting`

   *First author: Tianyi Men; venue: ACL 2025.* [[Paper]](https://arxiv.org/abs/2410.16155) -- Contagious jailbreak propagates through shared memory across agent topologies.

15. **WASP: Benchmarking Web Agent Security Against Prompt Injection Attacks** (2025) `scenario: web` `supporting`

   *First author: Ivan Evtimov; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2504.18575) -- End-to-end web-agent prompt-injection benchmark.

16. **ArtifactsBench: Bridging the Visual-Interactive Gap in LLM Code Generation Evaluation** (2025) `reward: verifier` `scenario: coding` `supporting`

   *First author: Chenchen Zhang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2507.04952) -- MLLM-as-Judge with temporal screenshots over 1825 tasks.

17. **CodeCriticBench: A Holistic Code Critique Benchmark for Large Language Models** (2025) `reward: verifier` `scenario: coding` `supporting`

   *First author: Alexander Zhang; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2502.16614) -- Two-task multi-difficulty critique benchmark with checklists.

18. **MTU-Bench: A Multi-granularity Tool-Use Benchmark for Large Language Models** (2025) `scenario: tool_use` `supporting`

   *First author: Pei Wang; venue: ICLR 2025.* [[Paper]](https://arxiv.org/abs/2410.11710) -- Five-granularity tool-use benchmark.

19. **Benchmarking Open-Ended Multi-Agent Coordination in Language Agents** (2026) `orchestration: swarm` `core`

   *First author: Kale-ab Abebe Tessera; venue: NeurIPS 2026 E&D.* [[Paper]](https://arxiv.org/abs/2606.08340) -- JAX-based open-ended multi-agent coordination benchmark (Alem) testing long-horizon soft specialization, communication, trading, and controllable difficulty.

20. **DecArena: Evaluating Large-Scale Decentralized Multi-Agent Collaboration** (2026) `orchestration: swarm` `scenario: tool_use` `core`

   *First author: Jiali Cheng; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2611.15521) -- Evaluates large-scale decentralized multi-agent collaboration under graph-constrained local communication and distributed tool/skill discovery.

21. **AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems** (2026) `orchestration: centralized` `core`

   *First author: Boxuan Zhang; venue: NeurIPS 2026.* [[Paper]](https://arxiv.org/abs/2605.08715) -- Reframes multi-agent failure attribution as online prefix auditing to alarm at the earliest decisive error before cascading trajectory failure.

22. **ToMAS: A Pilot Failure-Grounded Theory-of-Mind Benchmark from Multi-Agent LLM Failures** (2026) `partial RL` `reward: verifier` `credit: agent` `orchestration: centralized` `supporting`

   *First author: Muhammad Ashar Ishfaq; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2609.16986) -- Converts diagnosed MAST-Data multi-agent misalignment failures into a partner-state theory-of-mind benchmark and validates binary rewards in GRPO.

23. **One Frozen Simulator Is Not Enough: Simulator Collapse in Multi-Agent RL** (2026) `RL` `reward: hybrid` `credit: turn` `orchestration: centralized` `supporting`

   *First author: Simon Yu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2608.12253) -- Formalizes simulator collapse when training MARL agents against a single frozen LLM user simulator and introduces Co-Training and Verbalized Sampling.

### Surveys and Overviews (6)

1. **A Survey on LLM-based Multi-Agent System: Recent Advances and New Frontiers in Application** (2024) `partial RL` `core`

   *First author: Shuaihang Chen; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2412.17481) -- Survey of LLM-MAS architectures and applications.

2. **Multi-Agent Collaboration Mechanisms: A Survey of LLMs** (2025) `core`

   *First author: Khanh-Tung Tran; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2501.06322) -- Taxonomy of MAS collaboration mechanisms.

3. **Agentic Reasoning for Large Language Models** (2026) `partial RL` `supporting`

   *First author: Tianxin Wei; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2601.12538) -- Unified roadmap for agentic reasoning bridging thought and action.

4. **Reinforcement Learning Meets Large Language Models: A Survey of Advancements and Applications Across the LLM Lifecycle** (2025) `RL` `supporting`

   *First author: Keliang Liu; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2509.16679) -- Survey of RL across LLM full lifecycle.

5. **The Landscape of Agentic Reinforcement Learning for LLMs: A Survey** (2025) `RL` `core`

   *First author: Guibin Zhang; venue: TMLR.* [[Paper]](https://arxiv.org/abs/2509.02547) -- Covers 500+ works on Agentic RL; published in TMLR.

6. **Beyond Individual Intelligence: Surveying Collaboration, Failure Attribution, and Self-Evolution in LLM-based Multi-Agent Systems** (2026) `supporting`

   *First author: Shihao Qi; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2605.14892) -- Surveys the causal links across collaboration, failure attribution, and structural self-evolution in LLM-based multi-agent systems.

### Industrial Systems and Reports (6)

1. **Kimi K2.5: Visual Agentic Intelligence (Tech Report)** (2026) `RL` `reward: orchestration` `credit: orchestrator` `orchestration: swarm` `scenario: research` `case`

   *First author: Kimi Team; venue: Tech Report.* [[Blog]](https://www.kimi.com/blog/kimi-k2-5.html) -- Native vision + Agent Swarm + PARL training.

2. **Kimi K2.6 Tech Blog** (2026) `partial RL` `orchestration: swarm` `scenario: coding` `case`

   *First author: Kimi Team; venue: Tech Blog.* [[Blog]](https://www.kimi.com/blog/kimi-k2-6) -- Long-horizon coding + 300-agent coordination + Claw Groups.

3. **Introducing Codex** (2025) `partial RL` `orchestration: harness` `scenario: coding` `case`

   *First author: OpenAI; venue: Blog Post.* [[Blog]](https://openai.com/index/introducing-codex/) [[Link 2]](https://openai.com/index/introducing-the-codex-app/) -- Cloud-native parallel software-engineering agent.

4. **Creating Custom Sub-Agents (Claude Code Docs)** (2025) `orchestration: harness` `scenario: coding` `case`

   *First author: Anthropic; venue: Documentation.* [[Docs]](https://docs.anthropic.com/en/docs/claude-code/sub-agents) -- Claude Code built-in and custom sub-agent specification.

5. **Our framework for developing safe and trustworthy agents** (2025) `case`

   *First author: Anthropic; venue: Blog Post.* [[Blog]](https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents) -- Safe and trustworthy agent development framework.

6. **Building a C compiler with a team of parallel Claudes** (2026) `orchestration: swarm` `scenario: coding` `case`

   *First author: Anthropic Engineering; venue: Engineering Blog.* [[Blog]](https://www.anthropic.com/engineering/building-c-compiler) -- 16 parallel Claudes building a C compiler.

### Classical MARL Foundations (10)

1. **The Complexity of Decentralized Control of Markov Decision Processes** (2002) `core`

   *First author: Daniel S. Bernstein; venue: Mathematics of Operations Research.* [[Paper]](https://pubsonline.informs.org/doi/10.1287/moor.27.4.819.297) -- Original Dec-POMDP formalism; proves NEXP-complete complexity.

2. **Markov Games as a Framework for Multi-Agent Reinforcement Learning** (1994) `RL` `reward: individual` `credit: agent` `core`

   *First author: Michael L. Littman; venue: ICML.* [[Paper]](https://www.cs.duke.edu/courses/spring07/cps296.3/littman94markov.pdf) -- Foundational formulation of stochastic/Markov games for MARL.

3. **Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments** (2017) `RL` `reward: individual` `credit: agent` `orchestration: centralized` `core`

   *First author: Ryan Lowe; venue: NeurIPS 2017.* [[Paper]](https://arxiv.org/abs/1706.02275) -- MADDPG; canonical CTDE actor-critic for mixed cooperative-competitive MARL.

4. **Value-Decomposition Networks For Cooperative Multi-Agent Learning** (2018) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Peter Sunehag; venue: AAMAS 2018.* [[Paper]](https://arxiv.org/abs/1706.05296) -- VDN; additive value decomposition for joint Q from per-agent Qs.

5. **QMIX: Monotonic Value Function Factorisation for Deep Multi-Agent Reinforcement Learning** (2018) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Tabish Rashid; venue: ICML 2018.* [[Paper]](https://arxiv.org/abs/1803.11485) -- QMIX; monotonic mixing network for value factorisation.

6. **Counterfactual Multi-Agent Policy Gradients** (2018) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Jakob N. Foerster; venue: AAAI 2018.* [[Paper]](https://arxiv.org/abs/1705.08926) -- COMA; counterfactual baseline for per-agent credit assignment.

7. **The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games** (2022) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `core`

   *First author: Chao Yu; venue: NeurIPS 2022 D&B.* [[Paper]](https://arxiv.org/abs/2103.01955) -- MAPPO; PPO with centralized value function for cooperative MARL.

8. **Is Independent Learning All You Need in the StarCraft Multi-Agent Challenge?** (2020) `RL` `reward: individual` `credit: agent` `supporting`

   *First author: Christian Schroeder de Witt; venue: arXiv.* [[Paper]](https://arxiv.org/abs/2011.09533) -- IPPO; independent PPO competitive with CTDE on SMAC.

9. **Shapley Q-value: A Local Reward Approach to Solve Global Reward Games** (2020) `RL` `reward: shared` `credit: agent` `orchestration: centralized` `supporting`

   *First author: Jianhong Wang; venue: AAAI 2020.* [[Paper]](https://arxiv.org/abs/1907.05707) -- Shapley value-based credit assignment in cooperative MARL.

10. **Optimal Payoff Functions for Members of Collectives** (2001) `RL` `reward: individual` `credit: agent` `supporting`

   *First author: David H. Wolpert; venue: Advances in Complex Systems.* [[Paper]](https://doi.org/10.1142/S0219525901000188) -- Difference-rewards / Wonderful Life Utility; foundational credit assignment.
<!-- END GENERATED PAPER LIST -->

## Artifact Files

| Path | Contents |
|---|---|
| `papers/papers.csv` | Retained paper pool with 18 taxonomy fields |
| `papers/stopping.csv` | Evidence on stopping decisions in six later papers |
| `papers/excluded.csv` | Screening-decision log for excluded records |
| `papers/papers.bib` | BibTeX database used by the manuscript |
| `scripts/generate_readme_papers.py` | Regenerates the visible paper list in this README |
| `scripts/generate_stats.py` | Recomputes corpus counts and cross-tabs |
| `docs/STATS.md` | Generated statistics for the living catalog |
| `docs/claim_ledger.md` | Maps May survey claims to the frozen 84 rows |
| `docs/search_protocol_2026-04-26.md` | Search sources, query families, screening rules, and audit hooks |
| `docs/audits/coverage_stress_test_2026-05-03.md` | Stress test for sparse-credit claims under near-miss exclusions |
| `docs/audits/independent_spotcheck_2026-05-03.md` | Independent second-pass spot-check over 32 retained rows |
| `trace-schema/trace_schema.json` | Minimal orchestration-trace JSON Schema |
| `trace-schema/example_trace.json` | Valid illustrative trace |
| `trace-schema/validate_trace.py` | Dependency-free trace validator |

## Quick Start

Regenerate the visible README paper list after editing `papers/papers.csv`:

```bash
python scripts/generate_readme_papers.py
```

Regenerate the corpus statistics:

```bash
python scripts/generate_stats.py --write
python scripts/build_explorer.py
```

Validate the example orchestration trace:

```bash
python trace-schema/validate_trace.py trace-schema/example_trace.json
```

All commands use only the Python standard library.

## Taxonomy Fields

Each retained entry in `papers/papers.csv` is tagged with:

```text
key,title,first_author,affiliation,year,arxiv_id,venue,url,
category,is_rl,reward_type,credit_granularity,orchestration_form,
scenario,is_core,one_liner,verified,notes
```

The main controlled fields are:

| Field | Values |
|---|---|
| `category` | `rl_method`, `survey`, `benchmark`, `framework`, `industry`, `classical_marl` |
| `is_rl` | `yes`, `no`, `partial` |
| `reward_type` | `shared`, `individual`, `role`, `process`, `tool`, `debate`, `verifier`, `orchestration`, `hybrid`, `NA` |
| `credit_granularity` | `token`, `turn`, `message`, `tool`, `agent`, `role`, `orchestrator`, `team`, `NA` |
| `orchestration_form` | `centralized`, `planner_executor_critic`, `debate`, `swarm`, `hierarchical`, `harness`, `NA` |
| `scenario` | `coding`, `web`, `research`, `math`, `tool_use`, `debate`, `general`, `NA` |
| `is_core` | `core`, `supporting`, `case` |
| `verified` | `yes`, `partial`, `no` |

## Headline Counts

<!-- BEGIN CATALOG STATS -->
| Field | Counts across the living catalog |
|---|---|
| Category | `rl_method` 62 · `benchmark` 23 · `classical_marl` 10 · `survey` 6 · `industry` 6 · `framework` 4 |
| Reward type | `NA` 37 · `hybrid` 23 · `shared` 14 · `orchestration` 13 · `verifier` 8 · `debate` 6 · `individual` 4 · `role` 3 · `process` 3 |
| Credit granularity | `NA` 40 · `agent` 32 · `role` 16 · `orchestrator` 14 · `turn` 6 · `message` 2 · `token` 1 |
| Orchestration form | `NA` 36 · `centralized` 26 · `hierarchical` 18 · `debate` 12 · `swarm` 9 · `harness` 5 · `planner_executor_critic` 5 |
<!-- END CATALOG STATS -->

These counts are intended to support taxonomy claims, not field-wide prevalence estimates.

## Orchestration Trace Schema

An orchestration trace connects decisions, messages, tool calls and returns to aggregate rewards and costs. Content references can replace raw text. Per-event attribution and parallel speedups require additional measurements.

Minimal structural example:

```json
{
  "trace_id": "...",
  "task_id": "...",
  "events": [{"id": "e1", "t": 0, "type": "aggregate", "agent": "lead"}],
  "edges": [],
  "rewards": {},
  "costs": {"tokens": 0, "wall_clock_s": 0}
}
```

Supported event types:

```text
orchestrator_decision, spawn, despawn, message, tool_call,
tool_result, return, aggregate, human_intervention, safety_event
```

Supported edge types:

```text
temporal, causal, spawn, message, tool_dependency, return,
aggregate, safety_flow
```

## Update Policy

Pull requests and issues are most useful when they identify one of:

- A missing LLM-MAS RL or post-training method that changes a reward, credit, or orchestration taxonomy cell.
- A public industrial report with explicit multi-agent training evidence rather than only deployment-shape evidence.
- A benchmark that measures collaboration quality, parallel efficiency, protocol overhead, trace-level safety, or long-trace credit behavior.
- A correction to an existing tag in `papers/papers.csv`, with a citation and short justification.

Follow [the contribution checklist](CONTRIBUTING.md). When adding a paper, update `papers/papers.csv`, regenerate this README with `python scripts/generate_readme_papers.py`, regenerate statistics with `python scripts/generate_stats.py --write`, and explain which taxonomy claim changes.

## Citation

```bibtex

@article{zhang2026reinforcement,
  title={Reinforcement Learning for LLM-based Multi-Agent Systems through Orchestration Traces},
  author={Zhang, Chenchen},
  journal={arXiv preprint arXiv:2605.02801},
  year={2026}
}

```

## License

Paper-pool metadata and trace examples are released under CC0-1.0. Scripts are released under the MIT License.
