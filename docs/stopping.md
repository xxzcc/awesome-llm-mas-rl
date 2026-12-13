# What counts as a learned stop?

The [May 4 survey](https://arxiv.org/abs/2605.02801v1) found no explicit RL training for stopping in its [84 entries](../papers/snapshots/2026-05-04.csv). The [December catalog](../papers/papers.csv) contains later evidence. **IAPO trains a controller that can submit its current answer early.** The May finding should not be applied to the expanded catalog.

This December 13 follow-up examines the six added rows with `credit_granularity=orchestrator`. It is a targeted reading of the linked papers. It does not estimate prevalence across all entries.

## What is being stopped?

Use **runtime stopping** for an action that ends execution of the team and submits an answer. A forced horizon can coexist with an earlier policy choice. Stopping construction of a graph or expansion of a node concerns a different decision.

| Paper | Decision | Evidence and boundary |
|---|---|---|
| [IAPO](https://arxiv.org/html/2611.07495v1#S4.SS1) | End team execution | Sections 2–4.1 and [Appendix H, Table 3](https://arxiv.org/html/2611.07495v1#A8.T3) include EarlyStop / FinishEnsemble in the trained orchestrator's actions. Only the final decision forces stopping. This supports learned O5 within a cap. An isolated causal effect of stopping would require a separate ablation. |
| [MAGIC](https://arxiv.org/html/2609.26667v1#S4.SS2) | Finish graph construction | Sections 4.2–4.3 train STOP alongside role selection, with a forced final stop. The resulting graph still has to run. |
| [ASPO](https://arxiv.org/html/2609.32430v1#S3.SS1) | Finish one node's expansion | Sections 3.1–3.2 allow the branching head to choose zero children and define a return for that action. Other branches can remain active. |
| [Harness-RL](https://arxiv.org/html/2608.29641v1#S2.SS1) | Harness-managed control | Section 2.1 places termination in the harness. We did not establish a separately learned team stop. |
| [COLLATOR](https://arxiv.org/html/2605.14483v2#S3.SS2) | Design a collaboration structure | Sections 3.2–3.3 optimize roles, capacity and dependencies. A generated specification alone does not establish runtime O5. |
| [EvoRouter](https://arxiv.org/html/2610.35690v1#S4) | Select a configuration | Sections 3.2–4.4 optimize routing and configuration costs. We did not establish a runtime stop action. |

To extend this table, record the policy's action space, what ends, whether earlier termination is optional, and where the training objective includes that action. Keep the historical [claim ledger](claim_ledger.md) tied to its original corpus.
