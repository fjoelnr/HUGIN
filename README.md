# HUGIN — Thought and Discovery

**Phase 00: Foundation & Scientific Research | 2026-12-29 | research design, not an implemented system**

HUGIN investigates how human–AI collaboration can generate useful new ideas, testable hypotheses and reproducible knowledge. It is an independent research project, not another chatbot or a claim of autonomous intelligence. Its name evokes thought; MUNIN represents memory.

## Founding principles (draft)

1. Problem-first: define a question and a measurable need before choosing agents or models.
2. Separate creative exploration from evidential acceptance. Novelty is not truth; plausibility is not verification.
3. Preserve alternatives, counterexamples and negative results. Divergence comes before convergence.
4. Treat the human as a research partner and accountable decision-maker, not merely a prompt author.
5. Make evidence and assumptions traceable; distinguish observed results, inferences, hypotheses and decisions.
6. Compare against simple baselines at equal budgets; publish limitations and reproducible protocols rather than impressive anecdotes.
7. Keep model, runtime and storage replaceable. Use typed, versioned interfaces and least-privilege access.
8. Treat external content as data, and require explicit authorization for experiments and knowledge promotion.

## Research design

Research questions: Can structured creative operators improve the diversity, usefulness and testability of ideas over a one-pass LLM baseline? Does evidence-grounded exploration reduce unsupported claims without suppressing originality? When does collaboration outperform independent sampling? Which human interventions actually improve outcomes?

Candidate operators: combinatorial and analogical transfer, exploratory search, transformations of a conceptual space, abductive alternative explanations, counterfactual reasoning, constraint inversion, and quality-diversity search. All are experimental, not claims of invention.

### Initial literature map (selective, not systematic)

| Work | Implication for HUGIN | Limitation |
|---|---|---|
| [Boden, Creativity and artificial intelligence (1998)](https://doi.org/10.1016/S0004-3702(98)00055-1) | Distinguish combinational, exploratory and transformational creativity | Conceptual taxonomy, not an LLM validation |
| [Swanson, Medical literature as a potential source of new knowledge (1990)](https://pubmed.ncbi.nlm.nih.gov/2403828/) | Explore connections between otherwise disconnected literatures | Inference still requires independently checked evidence |
| [Mouret & Clune, MAP-Elites (2015)](https://arxiv.org/abs/1504.04909) | Retain diverse high-quality candidates across explicit behavior descriptors | Preprint; domain-specific descriptor and evaluator design |
| [Romera-Paredes et al., FunSearch (2023/2024)](https://doi.org/10.1038/s41586-023-06924-6) | Combine generation with an executable evaluator | Constrained program-search problems; not general creativity |
| [Doshi & Hauser (2024)](https://doi.org/10.1126/sciadv.adn5290) | Test collective diversity separately from individual output quality | Story-writing study; transfer to research needs testing |
| [Si, Yang & Hashimoto (ICLR 2025)](https://arxiv.org/abs/2409.04109) | Blind human evaluation of originality and feasibility; avoid LLM self-judgment alone | Evaluated proposals, not their eventual scientific impact |
| [ResearchAgent (2024)](https://arxiv.org/abs/2404.07738) | Literature grounding and iterative idea refinement | Evaluation of ideas is not independent confirmation |
| [AI Scientist (2024) and independent evaluation (2025)](https://arxiv.org/abs/2408.06292) / [Beel et al.](https://arxiv.org/abs/2502.14297) | Separate experiment execution and paper generation from actual validity | Independent assessment reports significant shortcomings; avoid autonomous acceptance |
| [Google AI co-scientist (2025)](https://arxiv.org/abs/2502.18864) | Compare human-guided hypothesis refinement and multiple generators | Biomedical, model-specific study; preprint-level evidence for generalization |
| [AlphaEvolve (2025)](https://arxiv.org/abs/2506.13131) | Evaluator-based evolutionary search for measurable tasks | Technical report; no blanket claim about open-ended reasoning |
| [AgentIdeaBench (2026)](https://arxiv.org/abs/2609.07611) | Compare fixed evidence vs active exploration under matched conditions | Recent preprint; assessor validity and generalization require review |
| [InsightAgents (2026)](https://arxiv.org/abs/2610.33366) | Evaluate distinct literature-grounded perspectives before assuming benefit from debate | Recent preprint; LLM judging is not independent scientific validation |

## Interfaces — proposed, not implemented

| Component | Responsibility and boundary |
|---|---|
| HUGIN | Problem framing, creative operators, candidate hypothesis archive, experimental proposals, evidence-linked outcomes |
| MUNIN | Authorized source and knowledge access; provenance and separate evidence/review/promotion gate; HUGIN does not directly write canonical knowledge |
| [FAF](https://github.com/fjoelnr/fjolnir-agent-framework) | Versioned task contracts, constraints, resolver, quality gates and execution records; structural checks do not prove truth or authorize tools |
| Gnomi | Human-facing research goal, consent, budget, task delegation and return of results; no privileged access by default |

Workflow: problem brief → authorized evidence snapshot → divergent operators → candidate archive → novelty/prior-art and feasibility review → experiment specification → separately authorized execution → evidence record → MUNIN promotion proposal. Negative results remain traceable. An unsupported idea can be valuable as a hypothesis; it must not enter the factual knowledge layer as fact.

Proposed portable contracts: ResearchQuestion, EvidenceContext, IdeaCandidate, Hypothesis, ExperimentPlan, ExperimentResult, PromotionProposal. JSON schemas and hashes for machine contracts, Markdown for readable narratives. Exact FAF/MUNIN/Gnomi contract versions must be verified before an integration is claimed. No runtime, model provider, database or MCP server is selected by this document. Local LLM tests will use Ollama through a replaceable adapter.

## Phase 00 work programme

- P00-A: founding charter and scoped literature review, including reproducible search and inclusion criteria.
- P00-B: define epistemic classes, creative operator taxonomy, prior-art assessment, novelty relative to a stated corpus/cutoff, diversity and utility dimensions.
- P00-C: interface inventory and versioned architecture decisions with MUNIN, FAF and Gnomi; no mutation of those projects.
- P00-D: preregister an offline benchmark: equal-budget one-pass, independent sampling and structured HUGIN variants. Include held-out problems, blinded human/independent judging, executable tests where available, diversity, feasibility, unsupported claims, cost, latency and failure rates. Separate assessed novelty from demonstrated discovery. Report uncertainty and negative results.
- P00-E: approve founding principles, open research questions and a minimally scoped experiment before Phase 01.

First candidate experiment: a bounded, non-sensitive algorithmic or toy scientific problem with a fixed evidence corpus and a known evaluator. Compare methods using the same model, source corpus, token/compute budgets and seed policy. Do not optimize against held-out evaluation or rely on self-reported novelty. Existing research domains may later provide authorized test problems, never private artifacts by default.

## Repository and publication policy

This is a public research repository. Do not publish private knowledge stores, secrets, non-public project data, or copyrighted full-text corpora. Publish only authorized original artifacts, references and reproducible public/synthetic fixtures. A licensing proposal (Apache-2.0 code, CC BY 4.0 original documentation, CC0 eligible original data) is pending owner review; no license has yet been applied. Do not imply that third-party material is relicensed.

Status: Phase 00 initiated. Literature mapping is an initial scoping pass; no benchmark run, implementation or integration is claimed.


## Phase 00 review package · 2026-12-29

Start with the [inventory and charter](docs/PROJECT_CHARTER.md) and [founding principles](docs/FOUNDING_PRINCIPLES.md). Review the [evidence map](docs/RESEARCH.md), [architecture decisions](docs/ARCHITECTURE.md), [contracts](docs/CONTRACTS.md) and [pilot protocol](docs/EVALUATION.md). P00-E remains open. Only the synthetic scoring and schema checks are executable.
