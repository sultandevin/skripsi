# Accept one allowed causally compatible workflow sequence

This short decision record locks in PORV's core pass/fail rule from 2 October 2026, plus its 7 October evaluation update. Read it when you need to explain why PORV accepts a trace if at least one possible order fits the workflow instead of demanding every order fit.

**In plain words:** When two services do not record a cause-effect link between events—say payment and shipping—more than one order could have happened. PORV says "fits the model" as long as *at least one* possible order is allowed, says "does not fit" only after checking every possible order, and says "cannot tell" if data is missing or search hits its limit. Fitting the model still does not prove the app truly enforced the rule.

**Key terms:** *existential workflow conformance* (accepting when at least one valid order fits the workflow model); *topological ordering* (a full sequence keeping every recorded cause before its effect); *causal-prerequisite checks* (simple rules asking whether a required earlier event is linked as a cause).

On 2 October 2026 the user chose existential workflow conformance: a complete observation is consistent if at least one topological ordering is accepted by the developer-defined state machine. This follows the original idea draft and replaces the first proposal's causal-prerequisite checks; requiring every ordering to be accepted would answer a stronger question. Acceptance does not establish actual causal enforcement, while rejection requires exhausting the compatible search space; incomplete evidence and resource cutoffs remain inconclusive.

## Evaluation amendment — 7 October 2026

**In plain words:** On 7 October, the main "at least one valid order" rule stayed the same, while the simpler prerequisite checker stayed on as a separate, limited second check. The plan also added three comparison checkers—raw timestamps, one fixed valid order, and clock-error intervals—so the evaluation stays fair and tests where clock-based checking can still win.

**Key terms:** *strict total order* (every event clearly ordered before or after every other event, with no overlapping ranges); *inconclusive* (returning "cannot tell" instead of guessing compatible or incompatible).

Existential DFA conformance remains the primary semantics. Following the user's review approval, retain causal-prerequisite reachability as a required, bounded second analysis for explicitly declared dependency rules, initially without repetition. Its outcomes concern supported prerequisites, not existential compatibility or arbitrary-DFA universal acceptance. Validate paths independently and evaluate application alarms against separate business-fault facts; missing a path alone does not establish early execution.

Required conformance comparators now include raw timestamps, a deterministic single topological ordering, and a conservative bounded-clock-error variant. The clock variant checks the DFA only when all projected event intervals establish a unique strict total order; overlapping intervals cause an inconclusive result. Clock bounds are declared before measurement and assumption violations are reported separately. Oracle agreement and clock invariance validate implementation; practical benefit requires separate application-fault evidence and search-sensitive cases.
