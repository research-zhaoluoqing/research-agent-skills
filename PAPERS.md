# Annotated bibliography

Each entry points to a specific public manuscript version. Follow the skill link for the input contract, an example and the limits of the adaptation. The seven-condition [paired effects exercise](skills/rigor-paired-effects/SKILL.md) is an additional original diagnostic.

## [Jin et al., Toward Generalist Autonomous Research via Hypothesis-Tree Refinement, §4.2–4.3, Alg. 1 p.7](https://arxiv.org/abs/2606.11926v1)

- [arbor-tree-replay](skills/arbor-tree-replay/SKILL.md) — Replay a hypothesis tree to distinguish scientific evidence from execution failures. This replay does not merge artifacts.
- [gm-research-loop](skills/gm-research-loop/SKILL.md) — Separate unique wins from regressions in a matched research comparison. This paired diagnostic is a local extension.

## [Lee et al., Meta-Harness: End-to-End Optimization of Model Harnesses, §3, Alg. 1 p.5](https://arxiv.org/abs/2603.28052v1)

- [harness-pareto](skills/harness-pareto/SKILL.md) — Find the quality and cost frontier for comparable harness evaluations. Point estimates omit uncertainty.

## [Zhang et al., AFlow: Automating Agentic Workflow Generation, pp.6–7 Eq.3 & Alg.1](https://arxiv.org/abs/2410.10762v4)

- [aflow-parent-mix](skills/aflow-parent-mix/SKILL.md) — Compute AFlow parent probabilities from mean development scores. Stop for missing scores or mismatched protocols.

## [Hu, Lu & Clune, Automated Design of Agentic Systems, pp.4–5, Appendix H](https://arxiv.org/abs/2408.08435v2)

- [adas-design-archive](skills/adas-design-archive/SKILL.md) — Check whether a proposed agent design duplicates an archived operation sequence. No generated code is executed.

## [Huang et al., Evo-Bench: Can Language Models Improve Agent Harness? §4.2 pp.6–7](https://arxiv.org/abs/2608.09096v2)

- [evo-suite-audit](skills/evo-suite-audit/SKILL.md) — Measure how well pilot tasks discriminate between harnesses across two suites. Never tune on a sealed evaluation.

## [Agrawal et al., GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning, p.6 Alg.2](https://arxiv.org/abs/2507.19457v2)

- [gepa-specialists](skills/gepa-specialists/SKILL.md) — Preserve specialist parents using GEPA per-task wins. This sampling distribution cannot select a winner using future outcomes.
- [paper-visual-coach](skills/paper-visual-coach/SKILL.md) — Teach a result using a small text chart and an explicit comprehension check. Bars illustrate supplied numbers only.

## [Blum & Hardt, The Ladder: A Reliable Leaderboard for Machine Learning Competitions, §3 Fig.1 p.6](https://arxiv.org/abs/1502.04585v1)

- [ladder-feedback](skills/ladder-feedback/SKILL.md) — Simulate thresholded feedback for an authorized development leaderboard. This simulation offers no access controls or general guarantee against leakage.

## [Kim et al., Towards a Science of Scaling Agent Systems, p.8 & §4.4](https://arxiv.org/abs/2512.08296v3)

- [agent-error-ratio](skills/agent-error-ratio/SKILL.md) — Compare team and single-agent error rates on matched tasks. The ratio alone does not explain coordination effects.

## [Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems, p.3 Eq.4–5](https://arxiv.org/abs/2505.00212v3)

- [who-when-replay](skills/who-when-replay/SKILL.md) — Identify the earliest decisive action from observed one-step interventions. An untested suspicion cannot establish causality.

## [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models, §3.1 p.5](https://arxiv.org/abs/2510.04618v3)

- [ace-delta](skills/ace-delta/SKILL.md) — Update a small playbook by applying deduplicated feedback events. Counts do not establish effectiveness.

## [Recursive self-improvement of AI research agents, pp. 2–5](https://arxiv.org/abs/2609.26457v1)

- [aide2-research](skills/aide2-research/SKILL.md) — Audit the gap between a submitted solution and the best recorded alternative. This adapter omits outer-loop model rewriting.

## [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses, pp. 3–6](https://arxiv.org/abs/2609.24972v3)

- [rrsi-guard](skills/rrsi-guard/SKILL.md) — Screen an atomic harness change against protected scores and a resource cap. This strict local gate does not fit the paper’s regularizer.

## [DAAF: From Failure Localization to Editable System Assets in LLM Agents, Table 2](https://arxiv.org/abs/2609.32498v1)

- [daaf-repair-audit](skills/daaf-repair-audit/SKILL.md) — Audit recovery and damage after applying registered repairs. No replacement model is trained and no patch is generated.

## [Error-Propagation Modeling for Failure Attribution in LLM-Based Multi-Agent Systems, pp. 5–6](https://arxiv.org/abs/2610.11600v1)

- [emfa-trace](skills/emfa-trace/SKILL.md) — Trace upstream suspects and repeated actions in a failed run. This deterministic triage omits the model verifier.

## [Agentless: Demystifying LLM-based Software Engineering Agents, §3](https://arxiv.org/abs/2407.01489v2)

- [agentless-patch-check](skills/agentless-patch-check/SKILL.md) — Screen proposed patches against reproduction and regression evidence. This receipt filter never executes a patch or ranks semantic correctness.

## [From Reproduction to Replication: Evaluating Research Agents with Progressive Code Masking, Fig. 3](https://arxiv.org/abs/2506.19724v1)

- [autoexperiment-audit](skills/autoexperiment-audit/SKILL.md) — Compare first attempts, actual submissions and hindsight success at one masking level. The helper evaluates records and does not execute research code.

## [ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery, Table 3](https://arxiv.org/abs/2410.05080v3)

- [science-delivery](skills/science-delivery/SKILL.md) — Separate program execution from correct autonomous research delivery. Unlike best-of-three scoring, this extension counts only the actual submission.

## [RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts, p. 1](https://arxiv.org/abs/2411.15114v2)

- [rebench-budget](skills/rebench-budget/SKILL.md) — Compare paired research scores at short and long time budgets. This is a paired summary without any benchmark environments.

## [Cost-of-Pass: An Economic Framework for Evaluating Language Models, Eq. 2](https://arxiv.org/abs/2504.13359v2)

- [cost-of-pass](skills/cost-of-pass/SKILL.md) — Estimate expected inference cost and compare realized batch value. The batch calculation extends the paper.

## [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, p. 1](https://arxiv.org/abs/2507.09089v2)

- [metr-worktime](skills/metr-worktime/SKILL.md) — Compare measured completion times across assisted and unassisted assignments. This descriptive summary omits the original regression and causal inference.
