# Proposal decisions and pending information

This file is a dated log of design decisions made for the thesis proposal between 2 and 7 October 2026. Read it when you want to know why a rule, term, or experiment scope was picked on a given date—keep in mind that later dated sections sometimes override earlier entries, and none of these entries are final experiment results.

Recorded on 2 October 2026 (Asia/Jakarta). This file is an editorial record, not an instruction embedded in the uploaded document.

## Input and accessible context

- Primary input: `/mnt/c/Users/devino suyudi/Downloads/draft penelitian okt 26.pdf`, five pages. Its PDF metadata reports creation on 14 September 2026; the supplied filename is preserved in this record.
- The Thesis project was accessible. **Create Bab I II Latex PDF** confirms the Indonesian/English title and the prior draft direction, and points to a previous standalone Bab I–II draft. That older PDF/source was not retrieved or copied into this proposal.
- **Explain RPRC and DPIs** supports the distinction between application interactions and consensus protocol implementations. Only relevant readable messages were used; opaque content-reference placeholders were not treated as retrieved content.
- Local supporting context: `/home/molly/university/porv/README.md`, `docs/decisions.md`, and demo/evaluation documentation. Those files were read without changes. They describe an existing causal verifier and a controlled demo, not completed thesis evidence or a timestamp comparison.
- The reference class, chapter order, and layout were studied previously. Its other author's research content was not reused.

## Research choices in this draft

**In plain words:** These table entries record the main ground rules chosen on 2 October 2026. The checker accepts a trace if at least one possible event order fits the workflow—which means it fits the model, not that the app is bug-free—and answers "inconclusive" whenever data is missing. It also requires independent labels, explicit custom cause-effect tags, and offline checking after runs finish.

**Key terms:** *existential workflow conformance* (accepting when at least one valid order fits the workflow); *topological ordering* (a full sequence keeping every recorded cause before its effect); *offline verification* (checking saved data after execution ends rather than live); *slice* (a smaller subset of events shown as context).

| Choice | Rationale and scope |
| --- | --- |
| Keep the supplied title | It states the method, application interaction target, and observation source. |
| Accept an observation if an allowed compatible sequence exists | User confirmed existential workflow conformance on 2 October: at least one topological ordering must be accepted by the developer-defined state machine. This follows Section E, step 5 of the idea draft and supersedes the first proposal's causal-prerequisite interpretation. Acceptance is consistency, not proof of actual causal enforcement or universal safety. |
| Add an inconclusive outcome | Missing telemetry or an ambiguous link cannot by itself establish an application violation. Completeness is an explicit controlled observation contract. |
| Treat business events as points | A span start must not be mislabeled as business completion. Parentage does not imply parent completion before a child. |
| Make additional instrumentation explicit | `porv.predecessors`, `porv.causal`, and completeness markers are application contracts rather than standard OpenTelemetry semantics. |
| Start with offline verification | Runtime data are collected during execution; a streaming monitor is not promised. |
| Use the same normalized inputs for required comparators | Four conformance strategies share the DFA, projection and evidence gates. The second prerequisite analysis uses explicit dependency rules and separate path labels. |
| Keep the timestamp comparison honest | Independent concurrency alone need not cause false positives. Clock offsets and missing required causality are separate test conditions. |
| Require independent labels | Independent enumeration/model checking or known constructions label observation consistency; application facts separately label actual business faults. Neither label comes from the evaluated verifier. |
| Distinguish independent runs and repeated timings | Timing repetition does not increase the number of independent accuracy observations. |
| Avoid global minimality claims | A displayed failed sequence cannot establish existential rejection. Exhaustive search on the full graph provides the conclusion; event slices provide context, with full-graph fallback if needed. |
| Test SDK interoperability | The local demo emits explicit OTLP-shaped JSON; the proposal plans at least one real SDK-export path rather than claiming this already exists. |

## Pending academic metadata and experimental choices

| Item | Current treatment |
| --- | --- |
| Supervisor and examiners | Supervisor named in `content/proposal/main.tex`; examiners remain `Belum ditetapkan`. |
| Seminar date | `Belum ditetapkan`; draft wording avoids claiming a completed defense. |
| Research start and duration | November 2026--January 2027, as stated in Bab IV. |
| Main rule interpretation | Resolved by the user: accept if at least one compatible sequence is allowed. State-machine syntax, application-specific models, and search limits remain implementation choices to calibrate. |
| Experimental machine and final SDK/runtime versions | To be selected and recorded before official collection. |
| Replication count, size matrix, clock offsets | Explicit initial design choices for calibration, not supplied facts or finished results. |
| Official UGM guide | Not present in the reference checkout; layout follows the source template pending reconciliation with a supplied guide. |

No results, measured performance values, supervisor approvals, or completed experiments are fabricated. The current document is a proposal for review.

## Recheck against the supplied idea draft

**In plain words:** The original five-page idea draft contradicted itself slightly: one rule accepted if *any* valid order fit the workflow, while the example next to it demanded a recorded cause-effect link—which disagrees when payment and shipping have no recorded link. The author confirmed the "at least one valid order" rule, and as of 2 October that checker had not been built yet.

Section E (page 3) explicitly proposes checking whether an execution exists that is consistent with both the partial order and protocol rules, and permits small state machines as well as simple dependencies. This supports workflow-sequence conformance as the intended direction. Its adjacent example instead requires an observed causal predecessor; the two statements can disagree when payment and shipping are unordered in the observed graph.

Section F (page 3) originally lists detection correctness (including false positives and false negatives), verification time, and counterexample size. Decision coverage and instrumentation effort were later recommendations, not original draft metrics. The user has now confirmed existential acceptance, and the LaTeX proposal describes the corresponding state-machine search. That verifier has not yet been implemented. External application selection and instrumentation remain pending; the evaluation now includes independent open-source applications alongside the controlled demo and synthetic graphs.

## Review revisions agreed on 5 October 2026

**In plain words:** On 5 October, the proposal was tightened so it never confuses fitting the model with catching real app bugs. It named OpenTelemetry Demo 2.0.2 as the required external target, defined clear pass gates before official runs, and listed which optional extras get cut first if time runs short.

**Key terms:** *S3* (shifting timestamps only, to check that PORV ignores clock values); *Cartesian product* (testing every single combination of every factor).

- Workflow conformance remains the primary objective; application-fault detection is a required separate practical evaluation. Acceptance respects every recorded causal dependency and does not establish actual enforcement of every prerequisite.
- S3 is a design-invariance check. The paired experiment measures changes in baseline decisions against the independent oracle, rather than claiming timestamp invariance proves better application-fault detection.
- Correctness gates require 100% agreement without abstain on the predefined complete small-graph suite, expected evidence-failure/cutoff outcomes, deterministic canonical outputs, one real SDK export path, and one external workflow. Operational targets are set in calibration and frozen before official collection; no invented timeout threshold or universal superiority requirement.
- One external application is required. Named target: OpenTelemetry Demo 2.0.2, commit `63649d6d6a59de88fb421b88c3c3a6185b6d21ad`, Apache-2.0; checkout publishes orders through Kafka and accounting consumes/logs them in this revision. Static source review is complete; execution, correlation, instrumentation, and independent fault labeling remain feasibility work. Current documentation's PostgreSQL behavior is not assumed for this older revision.
- An external replacement must be documented and frozen before experiments if the target is infeasible. A second application is optional. Cut optional second-app work, expanded large stress tests, and extra timing variations in that order. No full Cartesian product of experimental factors is promised.
- Added applicable table/figure/listing lists and aligned the seven stages. Local bibliography wording follows the Indonesian document while retaining original source titles and metadata.
- Official front-matter verification remains incomplete: the department's academic-documents page links the guide/template to an ownCloud share that was inaccessible during review. No originality declaration or removal of the separate cover/title page is justified from retrieved program guidance. Academic names and seminar date remain pending.

## Clarity pass agreed on 5 October 2026

**In plain words:** This same-day writing pass shortened both abstracts, trimmed the research questions to three, and switched to clearer Indonesian terms and the three verdict labels (compatible, incompatible, inconclusive). It also adopted PORV as the display name and drew a clear line between standard OpenTelemetry fields and custom additions.

- Shortened both abstracts to the core research story and reduced the research questions to three. Explanation work remains an objective and part of evaluation rather than a fourth compound question.
- Indonesian prose uses alur kerja, urutan parsial, mesin keadaan/keadaan, peristiwa, and kesalahan aplikasi. English equivalents are introduced where useful; standard OpenTelemetry and formal notation identifiers remain intact.
- Verifier outcomes are now **Kompatibel dengan model / Tidak kompatibel dengan model / Tidak dapat disimpulkan**. The third label is retained because resource cutoffs do not necessarily mean evidence is insufficient. Labels changed; existential acceptance and all evidence/search gates did not.
- The researcher-defined attribute namespace is **porv**, retaining the implementation tool name `porv`; the proposal display name is now **PORV**. `porv.predecessors` carries predecessor event IDs; `porv.causal` marks explicitly contracted causal links. This supersedes the proposal's `porv.*` examples, not the separate prototype implementation. Final serialization remains an implementation/calibration choice.
- Added a concise standard OTel/business-instrumentation/extra-causal-metadata boundary; introduced offline runtime verification earlier; defined formal-language “kata”; renamed S5 and S7.
- Timestamp sorting is explicitly a controlled comparison, not a state-of-the-art claim. A single deterministic topological ordering is discussed as an optional comparator only; no extra mandatory experiment or algorithm is added.
- Oracle agreement remains implementation validation. Empirical conclusions focus on decision changes, costs, evidence quality, and independently labeled application faults. Removed redundant acceptance caveats outside the designated interpretation sections.

## Proposal aligned with the execution pilot — 7 October 2026

**In plain words:** On 7 October, the proposal was updated to match the pilot results: normal single-order runs proved basic data collection and bounded completeness, but real business-fault tests and the new order-search checker were still unfinished. It also recorded that both orders of sender success and accounting processing count as valid normal runs.

**Key terms:** *`acp` and `apc`* (the two allowed orders: send attempt `a` first, then either client success `c` before processing `p`, or `p` before `c`).

- The verifier builds on the preliminary causal-prerequisite approach; existential DFA search remains unimplemented.
- OpenTelemetry Demo 2.0.2 is the initial external target. SDK collection, identities and bounded normal-run completeness have been exercised. Business-fault feasibility is still unresolved, so the documented replacement procedure remains applicable before official collection.
- The normal external model accepts `acp` and `apc`: attempted publication precedes client-reported success and accounting processing, while the two successors are unordered. Client success under `sarama.NoResponse` is not a broker acknowledgement. A repeated delivery is not inherently a business fault.
- Completeness covers only declared event types, one order, and a recorded collection boundary. Separate synced action journals, the accounting phase marker, source state, broker offsets and closed exporter snapshots support the pilot collection gate. Journals share trusted action instrumentation with the telemetry points and are not independent business-state oracles.
- Missing/extra business-action scenarios require separate closure profiles. Collection completeness must not require DFA acceptance or the expected normal action count. Unsupported closure stays inconclusive.
- Preliminary execution results are feasibility evidence. They neither satisfy the end-to-end SDK/verifier acceptance criterion nor supply a formal comparison or independently verified application-fault verdict. Detailed run results stay outside the proposal.

## Prototype naming — 7 October 2026

The proposal and research prose use **PORV**. The tool/executable, GitHub repository name and URL, filesystem paths, `porv.*` metadata, and existing instrumentation source identifiers retain their implementation names. This is a display-name change, not an implementation migration.

## Evaluation review adopted — 7 October 2026

**In plain words:** This 7 October decision made the comparison fairer by adding a single topological-order checker and a clock-interval checker as required baselines, overriding the earlier "optional" note. It also kept simple prerequisite checks as a bounded second analysis and added cases where reliable clocks catch shipping-before-payment bugs that PORV misses when no cause-effect link is recorded.

**Key terms:** *Kahn with lexicographic event-ID selection* (building one valid order by always picking the ready event with the smallest ID); *conservative timestamps* (widening each timestamp by a clock-error margin and refusing to guess when ranges overlap); *S7 vs S4* (both ship before payment, but S4 records a cause-effect link while S7 does not).

This supersedes the earlier optional-topological-comparator decision and the exclusion of prerequisite analysis from required scope.

- Raw timestamps, deterministic topological ordering (Kahn with lexicographic event-ID selection), and conservative timestamps with frozen absolute clock-error bounds are required comparators. The clock comparator abstains when projected intervals do not establish a strict total order; it neither searches alternatives nor repairs ordering from communication edges. Test within-bound and out-of-bound offsets separately and report decision coverage.
- Keep primary existential DFA semantics. Reuse prerequisite reachability as a bounded required second analysis for declared dependency rules, initially without repetitions; do not automatically derive it from arbitrary DFAs. Validate independent path labels separately from existential and application-fault labels.
- Split implementation validation, information-causality comparisons, search-sensitive comparisons, and practical application-fault detection. Independent enumeration prevents implementation self-labeling but does not make existential accuracy a neutral measure of practical superiority.
- Include swap-invariant models, mixed accepted/rejected extensions, deterministic choices that reject despite a witness, and reliable-clock S7 baseline wins. A shared clock across distinct processes must not accidentally introduce local-order edges that convert S7 into S4.
- Narrow the external three-checkpoint path to SDK integration, causal reconstruction, collection completeness and clock sensitivity. All normal extensions are accepted. Required controlled-application fault evaluation remains; external business-fault claims are conditional on demonstrated fault feasibility. Replace the external target if integration fails, rather than manufacturing business requirements to obtain faults.
- Existing pilot observations and prototype implementation were not changed; these are proposal requirements, not completed experimental results.

## Remaining methodology review adopted — 7 October 2026

**In plain words:** This final 7 October update locked in hard operational targets before running experiments—10 seconds, 1 million configurations (search states), 95% coverage, and at most 5% cutoffs—and made statistical tests and scaling plots mandatory. It also stated clearly in both abstracts that evidence of search helping comes from controlled and synthetic tests, not from the mostly sequential external app path.

**Key terms:** *constrained-topological-sorting hardness* (the theoretical result that finding a valid order matching a rule can become very slow in general as workflows grow wide); *order-ideal bound* (an upper limit on how many search states a graph can create based on its number of events and its width).

This supersedes the earlier post-calibration target-setting wording. [The prospective protocol](EVALUATION-PROTOCOL.md) records fixed core targets: 10 seconds or 1,000,000 configurations, at least 95% coverage and at most 5% resource cutoffs for complete selected graphs with 4–20 full-graph vertices, width at most 4 and 2–16 DFA states. These are design targets, not measured results. Machine selection and the design manifest precede calibration; fresh official cases are generated only after final manifest freezing. Slow cells are not removed.

- Statistics are required: independent base graphs/executions, clustered variants, paired percentile bootstrap CIs, exact McNemar with Holm correction for the eight planned application comparisons, and exact binomial intervals for independent base-observation FPR/FNR. The cell/profile manifest remains a required pre-generation deliverable.
- Added general constrained-topological-sorting hardness and the order-ideal bound via a width-w chain partition. The fixed-width polynomial bound is an algorithm derivation, not a new theorem or general polynomial-time claim. Width is controlled and checked from the full poset.
- Retain the title's runtime terminology with cited offline-RV justification. Added verified positioning against causal tracing, ShiViz, Petri-net alignment conformance and decentralized LTL monitoring.
- Minimum evidence gates stay required. Cut optional external faults/closure profiles first; stress tests and extra timing variants are optional. Prerequisite analysis stays bounded and complementary.
- Both abstracts explicitly locate search-benefit evidence in controlled/synthetic cases. Progress status is consolidated in one feasibility subsection with all three closure attempts; exact revisions, transport configuration and closure mechanics move to an appendix.
