# Targeted primary-source review · 2026-12-29

Continue to [Phase 00-B2 · Scientific foundations](#phase-00-b2-scientific-foundations) for six research questions and their proposed tests.

Question: which mechanisms warrant isolated tests when moving from ideation to reliable prediction? This is a purposive scoping pass at abstract, bibliographic or method-excerpt depth. No pooled effect estimates. The README backlog remains ungraded outside this sample.

## Search log and interpretation

Web search, first result per query, six retained records. Repeat the exact queries below, archive IDs and date, collapse preprint and proceedings by title, prefer the proceedings record. Include original methods or empirical studies with a traceable design implication. Exclude commentary, duplicate versions and claims without an identifiable primary artifact. Ranking changes over time. Replay the linked records for the fixed sample. English and site filters, top-one retrieval and single screening create substantial selection bias.

| Query | Primary record and observation | Design consequence and transfer limit |
|---|---|---|
| site:pubmed.ncbi.nlm.nih.gov Swanson undiscovered public knowledge 1986 | [Swanson 1986](https://pubmed.ncbi.nlm.nih.gov/3797213/), historical literature-linking case, bibliographic anchor only | Log each edge of an A–B–C analogy. The A–C link remains conjectural. No efficacy inference |
| site:arxiv.org MAP elites illuminating search spaces | [Mouret & Clune 2015](https://arxiv.org/abs/1504.04909), preprint, archives high performers by descriptor | Retain distinct prediction patterns. Change descriptor resolution in sensitivity analyses because arbitrary bins can inflate coverage |
| site:aclanthology.org hypothesis generation data HypoGeniC | [Hypothesis Generation with Large Language Models](https://aclanthology.org/2024.nlp4science-1.10/), workshop method, hypothesis bank and aggregation | Compare a selected explanation to independent candidates. Predictive utility can reward shortcuts and does not establish cause |
| site:arxiv.org Can LLMs generate novel research ideas Si | [Si et al.](https://arxiv.org/abs/2409.04109), blinded NLP proposal comparison, higher rated novelty with weaker feasibility signal | Separate feasibility and novelty, preserve dissent. Expert impressions cannot establish eventual impact |
| site:pubmed.ncbi.nlm.nih.gov Doshi generative AI collective diversity | [Doshi & Hauser 2024](https://pubmed.ncbi.nlm.nih.gov/38996021/), writing experiment, individual gains accompanied by greater similarity | Measure within-set and across-user convergence separately. Stories and scientific explanations have different success criteria |
| site:arxiv.org CoAuthor human AI collaborative writing dataset Lee | [Lee et al. 2022](https://arxiv.org/abs/2201.06796), interaction dataset for collaborative writing | Track proposal, rejection and revision events with consent. Acceptance frequency confounds convenience and value |

## From mechanism to test

| Operator | Required transformation | Failure probe |
|---|---|---|
| Combination | Join two partial rules with an explicit connective | Does either parent alone fit equally well? |
| Analogy | Map relations across cases and list a broken correspondence | Does reversing the mapping destroy the prediction? |
| Exploration | Vary parameters within a fixed rule language | Are all variants behaviorally identical? |
| Transformation | Change a permitted modeling assumption | Does the result still meet the original task constraints? |
| Abduction | Propose rival causes of one observation | Identify an observation separating them or label underdetermined |
| Counterfactual | Change one input while holding the others fixed | Check whether the intervention is admissible |
| Constraint inversion | Temporarily reverse a heuristic | Restore hard constraints before selection |

Quality-diversity is an archive policy. Keep all parents, mark a representative per behavior using visible fit and stable order, and withhold test labels. It is not an extra generator.

For open-domain prior art, freeze source IDs, date, search strings and exclusions before judging. Search synonyms and mechanism equivalents. Two readers cite the closest passage and code equivalent, incremental, distinct or unresolved. Keep disagreement and missing coverage visible. Report novelty only relative to that corpus. A new string can encode an old mechanism.

The central tension is that maximizing individual ratings may contract the set of available explanations. If structured prompts increase distinct behaviors while decreasing held-out accuracy, test selection separately using the same archived pool. If both decline, examine whether early evidence or operator constraints induce fixation before adding more agents.

## Phase 00-B2 Scientific foundations

**Research decision · 29 December 2026 · revision 0.1.** Test whether an intervention helps someone find an observation that separates plausible rivals. Keep a second record of ideas worth revisiting even when no such observation is available today. This gives speculative exploration room without rewarding unsupported claims.

This section extends the [original scoping pass](https://github.com/fjoelnr/HUGIN/blob/611f866615455ca1abb6f331c03aa3afb38f2a05/docs/RESEARCH.md). The six designs below are proposals. No HUGIN effects have been measured. [E01](EVALUATION.md), the [wire contracts](CONTRACTS.md) and [approval gates](PROJECT_CHARTER.md) remain unchanged.

### 1. Cognitive science of creativity · when to show examples

**Evidence.** [Smith, Ward & Schumacher, 1993](https://pubmed.ncbi.nlm.nih.gov/8289661/) compared sketches made after viewing three examples with sketches made without examples. In all three experiments exposed participants reused more example features. The measured outcome was feature inheritance. A copied feature can still be useful. [Baird et al., 2012](https://pubmed.ncbi.nlm.nih.gov/22941876/) found improved unusual-use performance on previously encountered problems after a low-demand activity compared with a demanding activity, rest or no break. The association with mind wandering leaves its causal contribution unresolved.

**Implication.** Separate access to constraints from exposure to suggested solutions. Gnomi could invite an independent sketch before showing analogies, then offer a later revisit. Essential facts and constraints stay visible throughout. A delay in model inference has no demonstrated cognitive analogue here.

**Discriminating study.** Randomize human participants to example-first or sketch-first using identical examples and total time. Blind coders to order and measure inherited *incidental* features using a list frozen before review. Track task satisfaction separately. If sketch-first merely lowers useful transfer, discard the default. Test incubation in a separate experiment with equal-duration active and rest controls, including fresh problems to check specificity.

### 2. Abduction and scientific hypotheses · what would distinguish the rivals?

**Evidence.** [Poole, 1989, pp. 1304–1305](https://ijcai.org/proceedings/1989/0209.pdf) formalizes the difference between a diagnosis compatible with observations and one from which observations follow given background knowledge. This is a distinction between logical models. It supplies no probability that a particular explanation is true. [Klahr & Dunbar, 1988](https://www.sciencedirect.com/science/article/pii/0364021388900079) studied discovery of an unfamiliar device function in two studies. The first, with 20 adults, identified two hypothesis-generation strategies. Their dual-space account motivates separate search over hypotheses and experiments. [Wason, 1960](https://doi.org/10.1080/17470216008416717) found only 6 of 29 participants reached the rule without an earlier erroneous conclusion in a task deliberately unfavorable to confirmation alone. This is a boundary case for test selection, not an estimate of ordinary reasoning failure.

**Implication.** Record background assumptions B, observation O and candidate H. In a deterministic domain check consistency of B plus H before asking whether it entails O. Mark compatibility alone as weak. For noisy observations require predicted distributions and a prespecified comparison rule. An explanation may remain undecided. Search for the most informative affordable observation separately from ranking explanations.

**Worked example.** Given 00 → 0 and 11 → 1, all three rules below fit. The labels A and B here denote input bits.

| Rival | Prediction on 01 | Prediction on 10 |
|---|---:|---:|
| Copy A | 0 | 1 |
| Copy B | 1 | 0 |
| A OR B | 1 | 1 |

Either unseen row separates two of three unordered pairs. If 01 yields 1, only Copy A is eliminated. A subsequent 10 yielding 1 leaves OR among these three. A 0 would instead leave Copy B. A fourth, unenumerated explanation may exist. Preserve the candidate-set boundary.

**Discriminating study.** Compare random unused probes with the probe maximizing the fraction of surviving pairs that disagree, holding the initial pool and probe count fixed. Resolve ties lexicographically. Compare hidden predictive accuracy and remaining rivals. Include trials where the correct rule is missing. Fewer survivors with worse prediction signals premature elimination. Stop on no survivors or no separating probe and report the two cases separately.

### 3. Computational creativity · separate generation, retention and selection

**Evidence.** [Mouret & Clune, 2015](https://arxiv.org/abs/1504.04909) describe MAP-Elites, retaining high performers within cells defined by behavior descriptors. Coverage depends on the chosen representation. [Romera-Paredes et al., 2023 online](https://doi.org/10.1038/s41586-023-06924-6) pair generated programs with systematic evaluation in FunSearch and report improved cap-set constructions. An executable objective makes comparison possible. This evidence does not establish a general measure of creativity.

**Implication.** Two verbally different candidates with identical predictions can occupy one behavioral cell while retaining distinct explanatory histories. Conversely a one-bit difference can create another cell without introducing a useful mechanism. Store the archive separately from the shortlist. Never route generated code directly into an executor.

**Discriminating study.** Replay a fixed pool larger than the shortlist. Compare visible-score top-k with one representative per prediction cell, filling remaining slots by the identical stable ranking. Define cells on a frozen public probe set, never on hidden outcomes. Use the same downstream selector. Measure exact-solution availability in the shortlist and selected accuracy separately. Repeat with coarse and fine partitions. If only cell count improves, there is no evidence for better selection. The four E01 outputs alone cannot test a top-four retention policy.

### 4. Serendipity · unexpected contact, recognition and follow-through

**Evidence.** [McCay-Peet & Toms, 2015](https://doi.org/10.1002/asi.23273) interviewed 12 professionals and academics about work-related serendipity. Accounts included conversational, textual and visual triggers. Retrospective accounts describe recognized episodes and omit many ignored cues. [Uzzi et al., 2013](https://pubmed.ncbi.nlm.nih.gov/24159044/) analyzed 17.9 million papers. A conventional citation core with some unusual combinations was associated with high citation impact. Citations are a proxy for attention. This observational association gives no causal prescription for retrieval.

**Implication.** Before revealing a cue, record the expected mechanism families and current next test. After exposure record the unexpected relation, a correspondence that fails, the changed prediction and the proposed check. Keep negative encounters in the denominator. A distant document alone earns no discovery credit.

**Discriminating study.** From an authorized frozen MUNIN fixture present three equally sized passages. Compare three topical hits, two topical plus a distant passage sharing a specified relation, and two topical plus a random distant passage matched for length and domain distance. Randomize at the problem level across matched blocks. Freeze retrieval rules and log rejected cues. Reviewers blind to condition judge whether the revised test separates a previously unresolved pair and is feasible. A second evaluator verifies the prediction independently.

Report the fraction of **all assigned problems** yielding an unexpected relation, a feasible new test and an independently supported prediction together. Count missing follow-up as unverified, with attrition reported separately. Also report each stage, false leads and review minutes. If the relation-based arm beats topical retrieval alone but ties random distance, the specific matching rule lacks support.

### 5. Human–AI co-creativity · who contributes what, and when?

**Evidence.** [Doshi & Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290) and their [study data description](https://doi.org/10.5061/dryad.qfttdz0pm) distinguish no assistance from optional access to one or up to five story ideas. Rated creativity improved while stories became more similar. Assignment to access differs from choosing to use a suggestion. [Qin et al., 2025](https://arxiv.org/abs/2502.06197) compared early assistance and independent ideation first in a controlled writing task with 60 participants. Early use reduced original idea counts and reported creative self-efficacy and self-credit. Task and outcome differences make these results compatible. [Si, Yang & Hashimoto](https://arxiv.org/abs/2409.04109) report higher novelty ratings and a weaker feasibility signal for model-generated NLP proposals in a blinded comparison. Proposal scores leave execution success unknown.

**Implication.** Gnomi should offer a choice of suggesting, challenging or waiting. Attribute the initiating idea, material revision and final decision separately. A person who rejects every suggestion may still benefit. Preserve abstention and veto. Log only consented, minimal event categories.

**Discriminating study.** Counterbalance human-only, model-only, human-first and model-first conditions on matched tasks without repeating a problem for a person. Match total time and cap model resources wherever used. Compare collaboration against each solo baseline separately. Analyze assignment regardless of suggestion uptake. Aggregate by participant and task, retaining shared model-only runs as shared observations. Report blind utility, mechanism overlap across people and self-reported agency separately. Improved ratings with reduced agency or convergence require an explicit trade-off decision.

### 6. Epistemology and validation · what kind of support was obtained?

**Evidence.** [Botvinik-Nezer et al., 2020](https://doi.org/10.1038/s41586-020-2314-9) gave 70 teams one imaging dataset and nine prespecified hypotheses. Workflows differed across teams and conclusions varied despite agreement at intermediate stages. [Open Science Collaboration, 2015](https://pubmed.ncbi.nlm.nih.gov/26315443/) replicated 100 studies from three psychology journals. Statistical significance, effect-size agreement and subjective assessment gave different summaries. Neither study provides a transferable failure rate for HUGIN.

**Implication.** Separate computational replay on the same inputs, robustness under reasonable alternative choices and replication with new independent observations. A high novelty rating supplies none of these. Track which claims each check addresses. Negative evidence stays attached to the claim even if a later run succeeds.

**Discriminating study.** Freeze one primary analysis. Have a second reader recompute it from raw records. Then vary a declared choice such as failure handling and report sign and decision changes alongside the primary estimate. Finally repeat on independently generated cases. An exact replay with a reversed replication effect supports computational consistency only. A replay mismatch triggers an audit before interpretation.

### Cross-field decisions and boundaries

| Proposed priority | Change to test | Evidence that would change the decision |
|---|---|---|
| 1 · HUGIN | Separate candidate creation, selection and probe choice | If the correct candidate is usually absent, improve generation before optimizing the selector |
| 2 · MUNIN boundary | Compare topical, relational and random cues in an offline snapshot | Drop relation matching if it adds review cost without improving verified yield over random cues |
| 3 · Gnomi boundary | Offer independent framing before assistance | Keep timing optional if subgroup outcomes, agency or usefulness diverge |
| Throughout · FAF boundary | Bind frozen plan, model digest, snapshot, outputs and deviations to a run record | Missing provenance prevents a replay claim even if the answer looks right |

For a future offline pilot, place the prediction matrix, expectation record, cue assignment and reviewer judgments in a study manifest linked by artifact IDs. These are proposed research annotations outside schema 0.1.0. Do not insert undeclared keys into existing messages. FAF gates check process compliance. MUNIN retains promotion authority. Gnomi conveys human decisions. Ollama remains the only local inference platform. No external service or participant data is required for the first synthetic comparison.

**Recommended sequence.** First run the approved version of E01 when authorized. Diagnose generation versus selection by comparing exact-solution availability with selected performance. Then preregister a separate active-probe study using the same families with new cases and a sealed final evaluation set. A queried label must never also count as a hidden test label. Human studies require separate consent and review. None of these follow-ups is registered or approved by this note.

### Search and appraisal record

Targeted web search on 2026-12-29, up to four results per query. Select original experiments, formal contributions, datasets and observational studies with an identifiable unit or mechanism and a concrete transfer risk. Collapse duplicate records by work, retain data documentation as a companion and exclude commentary. The 14 works above form a purposive sample. English queries, rank truncation, single screening and selective reading limit coverage. No pooled effect or claim of exhaustiveness.

Most readings were at abstract or indexed-summary depth, including the arXiv records. Additional excerpts covered Poole's formal comparison, the trigger section of McCay-Peet & Toms and the Doshi–Hauser design and data description. No independent reanalysis was performed. Use the linked records to reproduce this reading set. Search rankings and unversioned preprints may change. Pin exact versions and inspect full methods before adopting quantitative thresholds.

Queries leading to included records, grouped by the sections above:

1. `Baird inspired by distraction incubation creative mind wandering pubmed` · `Smith Ward Schumacher constraining effects examples creative generation experiment`
2. `abduction formal theory abductive diagnosis consistency minimal explanations Poole logic abduction Kakas Eshghi` · `Klahr Dunbar dual space search scientific reasoning 1988 BigTrak` · `Wason 1960 failure eliminate hypotheses conceptual task triples`
3. `site:arxiv.org MAP elites illuminating search spaces` · `site:nature.com mathematical discoveries program search FunSearch`
4. `serendipity scientific discovery interviews scientists serendipity unexpected research empirical study McCay Peet` · `"Investigating serendipity" trigger connection follow-up McCay Peet Toms model` · `site:science.org unexpected connections scientific prize winning discoveries Foster surprise OR site:pubmed.ncbi.nlm.nih.gov atypical combinations scientific impact Uzzi`
5. `site:pubmed.ncbi.nlm.nih.gov Doshi Hauser creative diversity` · `site:pmc.ncbi.nlm.nih.gov Doshi short stories 293 writers similarity` · `"Generative AI enhances" stories more similar 293 writers Doshi Hauser abstract` · `site:arxiv.org human AI writing timing ideas creativity fixation experiment ideation` · `site:arxiv.org Can LLMs generate novel research ideas feasibility blinded`
6. `site:nature.com variability analysis same data many analysts neuroimaging Botvinik Nezer` · `site:science.org estimating reproducibility psychological science 2015 OR site:pubmed.ncbi.nlm.nih.gov reproducibility psychology`
