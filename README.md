# Research Agent Skills

**23 independent skills · 20 research papers · Python 3.10+ · standard library only**

Answer a concrete question about a research agent using the records you already have. Which specialist does an average score hide? Did a repair beat a simple rerun? Did review time erase a speedup?

Each folder contains an English `SKILL.md`, an offline Python helper, and a small synthetic JSON example. Start with the [annotated bibliography](PAPERS.md) or pick a question below.

## Try one example

From the repository root, in Bash or PowerShell, run

```sh
python demo.py daaf-repair-audit
```

Two toy tasks start with one failure and one success. An unchanged rerun still fails on the first task. The edit fixes it and preserves the second result.

```json
{"recovery": 1, "rerun": 0, "regression": 0}
```

That gives a recovery rate of 100% on **one** failure. The example checks the accounting. It cannot tell us how a new repair will perform.

## Use your own records

Run `python demo.py` to list names. To evaluate a file, use `python demo.py cost-of-pass my-batch.json`. Each skill documents the field order and expected units. Exit code 2 means invalid input. Check that records come from comparable tasks before interpreting results.

For a skill-aware assistant, copy the chosen folder under `skills/` into your personal skills directory, for example `~/.codex/skills/`. Keep any same-named local version intact. Start a fresh session and try **$gepa-specialists Which candidate wins only on a rare task? Use the bundled example.** The Python commands work independently of assistant discovery.

## Skill catalog

### Design and research memory

| Skill | Example question | Expected observation |
|---|---|---|
| [arbor-tree-replay](skills/arbor-tree-replay/SKILL.md) | Which nodes need repair? | Only h supports the root. Repair e and keep j pending. |
| [adas-design-archive](skills/adas-design-archive/SKILL.md) | Does adding a check repeat the old design? | The new check leads to REVIEW. It has no measured score. |
| [ace-delta](skills/ace-delta/SKILL.md) | Did the repeated event count twice? | Rule b has one helpful event. Rule a is unchanged. |
| [gm-research-loop](skills/gm-research-loop/SKILL.md) | Is zero gain the same as identical behavior? | One gain cancels one regression. |
| [paper-visual-coach](skills/paper-visual-coach/SKILL.md) | How do two equal selection weights look? | Both candidates fill five of ten positions. |

### Selection and evaluation

| Skill | Example question | Expected observation |
|---|---|---|
| [harness-pareto](skills/harness-pareto/SKILL.md) | Which designs survive the cost comparison? | Keep a and b. Candidate a dominates c and d fails validation. |
| [aflow-parent-mix](skills/aflow-parent-mix/SKILL.md) | How likely is each parent? | b receives about 0.805 and a about 0.195. |
| [evo-suite-audit](skills/evo-suite-audit/SKILL.md) | Are the two suites aligned? | Both sensitivities and suite alignment equal -1. |
| [gepa-specialists](skills/gepa-specialists/SKILL.md) | Which specialist should survive? | A and B receive two thirds and one third. C is dominated. |
| [ladder-feedback](skills/ladder-feedback/SKILL.md) | What losses would participants see? | The public sequence is 0.50, 0.50, 0.40. |
| [aide2-research](skills/aide2-research/SKILL.md) | Did the agent submit its strongest draft? | It submitted 0.5 while the observed ceiling was 0.9. |
| [rrsi-guard](skills/rrsi-guard/SKILL.md) | Can a larger average justify a protected loss? | Hold the change because slice b lost ground. |

### Diagnosis and repair

| Skill | Example question | Expected observation |
|---|---|---|
| [who-when-replay](skills/who-when-replay/SKILL.md) | Who made the earliest decisive error? | The worker at step 2. Step 3 also flips the outcome. |
| [daaf-repair-audit](skills/daaf-repair-audit/SKILL.md) | Did the repair outperform a rerun? | It recovered the failed task and preserved the clean task. |
| [emfa-trace](skills/emfa-trace/SKILL.md) | Which source might explain a repeated lookup? | Inspect step s1 and the repeated lookup. |
| [agentless-patch-check](skills/agentless-patch-check/SKILL.md) | Which patch qualifies for human review? | Only p2 fixes the reproduction without breaking old tests. |

### Research delivery and cost

| Skill | Example question | Expected observation |
|---|---|---|
| [rigor-paired-effects](skills/rigor-paired-effects/SKILL.md) | Does routing outperform centralized access? | Transfer gains 100 points in this toy row. Organization gains zero. |
| [agent-error-ratio](skills/agent-error-ratio/SKILL.md) | Did the team reduce errors? | It fixed one and broke two. The error ratio is 2. |
| [autoexperiment-audit](skills/autoexperiment-audit/SKILL.md) | Was an available solution missed? | The second attempt passed but the submitted first attempt failed. |
| [science-delivery](skills/science-delivery/SKILL.md) | How many tasks were solved without intervention? | Both programs ran. Only one was correct and it required help. |
| [rebench-budget](skills/rebench-budget/SKILL.md) | Does the advantage persist at a longer horizon? | The lead of 2 becomes a deficit of 1. |
| [cost-of-pass](skills/cost-of-pass/SKILL.md) | Does another accepted result pay for extra review? | Expected cost per pass is 4. The matched batch gains 3 after costs. |
| [metr-worktime](skills/metr-worktime/SKILL.md) | Did shorter drafting save time overall? | Review and rework raise the total by 20 percent. |

## A practical evaluation sequence

1. **Freeze the comparison.** Record the same task roster, resources and grader for both arms. Use `gm-research-loop` to separate unique wins from lost wins.
2. **Check the mechanism.** Use `emfa-trace` to propose a dependency, then `who-when-replay` only when isolated intervention outcomes exist.
3. **Check delivery.** Use `daaf-repair-audit` to compare with unchanged reruns. Use `science-delivery` to separate successful execution from correct, unassisted delivery.
4. **Price the difference.** Include setup, retries, verification and labor once each. Use `cost-of-pass` on the matched batch. If the value of a successful delivery is unknown, report the cost difference without claiming profit.

Each step needs its own evidence and schema. No helper calls a model, executes a submitted patch, or opens a benchmark. These are small adaptations of selected ideas. They do not reproduce the papers' full systems.

## Verify and contribute

Run `python verify.py` to test every bundled example, self-test and empty-input rejection. Contributions should include a primary reference, a small synthetic example, its expected interpretation and a failure case. Keep personal records, tokens and third-party datasets out of examples.

[MIT license](LICENSE) for the original code and documentation. Papers remain with their respective rights holders.
