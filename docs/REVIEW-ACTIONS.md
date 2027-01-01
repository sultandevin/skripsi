# Review actions — 5 October 2026

This file is a dated checklist showing how reviewer comments were addressed in the thesis *proposal* PDF between 5 and 7 October 2026. Read it when checking what changed in each proposal revision and what was still pending at the time—it tracks the proposal draft, not the finished thesis or final experiments.

**In plain words:** Each row pairs a 5 October reviewer concern with what was fixed in the proposal: separating model fit from app bugs, naming the external demo app, adding missing literature, and honestly flagging items still waiting on people or inaccessible university guides.

**Key terms:** *circularity* (judging a checker using labels built from its own rule or definition); *S7 detection gap* (shipping before payment with no recorded cause-effect link, so PORV misses it); *overfull boxes* (LaTeX lines poking past the page margin).

| Review item | Action and status |
| --- | --- |
| Circularity / headline claim | Revised: conformance is primary; oracle independence stated; S3 is design invariance, paired baseline changes measured, application faults evaluated separately. |
| S7 detection gap | Revised: an actual prerequisite violation must be established independently; consistent observations on faulty executions count as missed faults in the application matrix. |
| External application count and identity | Revised: one required external workflow, OpenTelemetry Demo 2.0.2 at commit 63649d6d6a59de88fb421b88c3c3a6185b6d21ad. Subsequent 7 October pilot established execution, SDK checkpoint correlation and bounded normal-run collection completeness. Independent business-fault cases, broader closure profiles and formal evaluation remain B2–B3 work. Replacement procedure explicit. |
| Success criteria | Revised: 100% small-graph suite agreement without abstain, evidence/cutoff cases, canonical determinism, SDK and external-workflow deliverables. Workload, timeout, coverage and timeout-rate targets are calibrated and frozen before official experiments. |
| Six-month scope | Revised: no full factorial design; external second app and 1,000–5,000-event extensions optional; explicit cut order. Core correctness, external workflow and SDK retained. |
| Literature | Added Fidge, Mattern, Chase–Garg, Leucker–Schallhart, and Omer et al.; scope differences stated, no new algorithm claim. Added pinned application source. Full Fidge scan retrieval failed; source notes disclose verification limits. |
| Front matter lists | Added tables, figures and listings, including contents entries. |
| Approval metadata | Still pending: supervisor, examiners and seminar date require actual academic information. |
| Originality declaration / near-duplicate title pages | Verification pending: official departmental guide link located, but share contents inaccessible (HTTP 401 on public WebDAV). Separate inherited cover/title page preserved; no declaration or signature fabricated. |
| Revision-history wording | Removed specified leftovers; substantive semantic distinctions retained. |
| Seven stages | Figure and prose use matching grouping. |
| Metrics | Abstracts and methodology consistently use accuracy, coverage, verification time and explanation size; application-fault metrics separate. |
| Language and citations | Clarified heading, topological search and instrumentation wording; italicized technical terms in Indonesian prose. Local plainnat adaptation uses dan/dkk./Dalam/hlm.; original titles retained. Official style conformity remains unverified. |
| Verification | Full multi-file proposal and diagram build passed; 45 pages, 18 resolved bibliography entries, no LaTeX warnings or overfull boxes. Representative list, diagram, external target and criteria pages visually inspected. |

The proposal remains for supervisor review. Formal evaluation results, full external fault feasibility, calibrated operational values and program-specific front-matter compliance are not claimed. Preliminary collection results are reported separately from formal evaluation.

## Subsequent clarity review — 5 October 2026

**In plain words:** This pass made the proposal easier to read—one-page abstracts, three research questions, clearer terms, and fewer repeated caveats—without changing the core rule or adding new experiments.

Applied priority items 1–8 and 12–16: one-page Indonesian/English abstracts; three research questions; explicit model-compatibility outcomes with inconclusive retained for evidence and resource limits; early S7 example and offline explanation; standard/custom instrumentation separation; PORV namespace definitions; controlled-baseline framing; descriptive S5/S7 names; consistent Indonesian terminology; definition of formal-language words; reduced duplicate caveats.

Item 9 is discussion only: a deterministic single topological ordering remains an optional comparator. Items 10–11 and 17–23 are preserved: independent oracle validation, separate application labels, unchanged existential DFA semantics, completeness contract, honest novelty, inconclusive cutoffs, and deterministic explanations with full-graph fallback. No new formalism or required experiments were added.

Final proofreading and full build cover references, equations, captions, terminology, and representative PDF pages. Existing metadata/template/feasibility/calibration tasks remain pending.

## Pilot-aligned methodology update — 7 October 2026

**In plain words:** After the 7 October pilot runs, Chapters I and III of the proposal were updated to document the three events, the non-blocking sender behavior, and the limited completeness gate. The proposal rebuilt cleanly to 50 pages, while the new order-search checker and official experiments remained unfinished.

Chapter I distinguishes the initial external target from final fault feasibility. Chapter III specifies the three SDK checkpoints, the `NoResponse` producer interpretation, explicit predecessor edges, both normal event orders, separate action-ledger reconciliation, phase-aware source freezing, broker offset evidence, and graceful collector closure. Completeness is limited to the declared business-event scope; the normal three-action gate is explicitly not a closure policy for missing/extra-action fault scenarios. Trusted action journals are not substituted for an independent business-fault oracle.

The implementation plan builds on the existing causal-prerequisite approach. The schedule distinguishes preliminary collection work from the pending DFA implementation, independent labels, fault profiles and formal experiments. Detailed runs and controls remain in the pilot notes; the proposal includes only a short feasibility status. Pending academic names, seminar date and official template verification are preserved.

Verification: the full proposal compiled to 50 A4 pages with all 18 bibliography entries and cross-references resolved. The final log contains no warnings, overfull boxes or underfull boxes. The new checkpoint table/listing, closure procedure and feasibility pages were rendered and visually checked. Long table columns were adjusted for readable wrapping without changing research semantics.

## Evaluation review — 7 October 2026

**In plain words:** This update made the planned comparison tougher by adding single-order and clock-interval baselines, keeping prerequisite checks as a second analysis, and including cases where reliable clocks beat PORV. The proposal rebuilt cleanly to 53 pages as an updated plan, not completed tests.

| Review concern | Adopted change |
| --- | --- |
| Definition-favored comparison | Separate oracle/invariance implementation validation from causal-information comparisons, search benefits and independently labeled application faults. |
| Weak timestamp baseline | Require deterministic topological ordering and a conservative timestamp variant with frozen clock-error intervals and explicit abstention on ambiguous timing. |
| Search benefit and prerequisite gap | Require swap-invariant and mixed-acceptance cases; retain bounded causal-prerequisite analysis with independent path labels and separate application-fault metrics. |
| S7 baseline wins | Require reliable-clock early-action cases, reporting timestamp success and existential misses; preserve the unordered graph across distinct processes. |
| Tiny external evaluation | Explicitly limit the external path to integration evidence, with both normal orders accepted. Controlled application faults remain required; external business-fault claims require independent evidence. |

The topological comparator is now mandatory, superseding the 5 October optional-only entry. Existential acceptance remains the primary semantics. The proposal changes do not claim implemented comparators or completed fault experiments.

Verification: rebuilt the complete multi-file proposal to 53 A4 pages with 18 resolved bibliography entries. The final log contains no warnings, unresolved references, overfull boxes or underfull boxes; the diff passes whitespace checks. Both one-page abstracts, the updated architecture diagram and the comparator/prerequisite sections were visually inspected.

## Statistics, complexity and scope review — 7 October 2026

**In plain words:** The last 7 October proposal pass locked in the statistical tests, fixed-width speed bounds, and prospective targets before calibration, added more background papers, and trimmed optional scope first. It rebuilt cleanly to 60 pages before any official experiments began.

- Committed statistical methods and independent sampling units; no optional-inference wording remains. Paired comparisons include abstention coverage and cluster-aware uncertainty.
- Added verified constrained-topological-sorting hardness, derived ideal/configuration bounds for fixed width and controlled-width scaling plots.
- Set prospective numerical operational targets before calibration and formal corpus generation; recorded the freeze sequence in EVALUATION-PROTOCOL.md.
- Added primary-source literature on X-Trace, Dapper, Pivot Tracing, ShiViz, Petri-net alignments, decentralized LTL monitoring and offline RV. Source notes disclose metadata differences and distinguish our complexity derivation from cited results.
- Added risk–coverage analysis with a prespecified clock-bound sweep. Search-benefit evidence is explicitly controlled/synthetic in both abstracts.
- Reduced optional external fault/closure work first while retaining minimum evidence gates. Consolidated pilot status into one feasibility table with all three attempts, and moved revision/configuration/closure details to an appendix.

The protocol is prospective, not evidence that experiments have been run or that targets have been achieved.

Verification: the complete proposal rebuilt to 60 A4 pages with 30 resolved bibliography entries, no LaTeX warnings, unresolved references, overfull boxes or underfull boxes. Both abstracts remain one page. The complexity bound, paired-analysis text, pilot table, numerical targets and appendix numbering were visually checked. The diff passes whitespace checks.
