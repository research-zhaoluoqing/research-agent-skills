# Research questions for the next iteration

These are reading recommendations and proposed tests. They are separate from the runnable catalog. A method that worked in a simulator or a physics dataset still needs an independent test on research workflows.

| Capability | Primary reading | Smallest useful check |
|---|---|---|
| Error localization | [EMFA](https://arxiv.org/abs/2610.11600) and [DAAF](https://arxiv.org/abs/2609.32498) | Compare a suspected step with an actual isolated repair. Also measure unchanged reruns. |
| Reconstructing success | [Backplay](https://arxiv.org/abs/1807.06919) and [First return, then explore](https://arxiv.org/abs/2004.12919) | Restore successively earlier checkpoints and remove one action at a time. Measure whether the full path can be replayed from the start. |
| Missing factors | [Discovering State Variables Hidden in Experimental Data](https://arxiv.org/abs/2112.10755) | Find matched observations with different next outcomes. Test an additional state variable on new groups. A useful representation need not identify a unique physical cause. |
| Mathematical relationships | [AI Feynman](https://arxiv.org/abs/1905.11481) | Fit a compact symbolic relationship on a development range and compare extrapolation with a simple baseline. Check units and counterexamples. |
| Discriminating experiments | [Deep Adaptive Design](https://arxiv.org/abs/2103.02438) | Write competing predictions before observing results. Compare information gained at equal total cost, including the cost of learning the design policy. Optimality depends on the model and objective. |
| Causal mechanisms | [Causal inference using invariant prediction](https://arxiv.org/abs/1501.01332) | Specify possible interventions and test whether a conditional relationship transfers. If environments cannot distinguish two explanations, report both. |
| Prospective prediction | [ForecastBench](https://arxiv.org/abs/2409.19839) | Freeze one probability per unresolved case, the comparison rule and a resolution date. Score both arms on identical cases using mean squared probability error for binary outcomes. |
| Independent validation | [PaperBench](https://arxiv.org/abs/2504.01848) and [Bayesian Approaches to Designing Replication Studies](https://arxiv.org/abs/2211.02552) | Check access, independent implementation, scoring criteria and the number of independent groups affordable under a conservative effect prior. Report sensitivity to the prior. |

## A prospective test

A rule reconstructed from past successes must identify an action using only information available before the choice. Freeze the rule and a strong simple comparator. Log both predictions and the abstention policy before observing new outcomes. Record cases where each alone succeeds. A zero net difference could indicate identical decisions or offsetting gains and losses. Evaluate on new groups and account for the cost of collecting each additional factor.
