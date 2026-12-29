# Architecture decisions · 0.1 · proposed

## ADR-001 · A portable research record

Gnomi presents a bounded question. A policy adapter checks scope against an externally approved task. A read adapter supplies an immutable MUNIN snapshot. HUGIN explores, archives, critiques and proposes a test. An isolated evaluator receives only the frozen plan and authorized inputs. A reviewer returns a scoped result to Gnomi and may separately request MUNIN review.

Use immutable JSON artifacts and derived Markdown views. Store revisions as new IDs with provenance. This adds bookkeeping but allows offline replay without a shared database. Nothing in an artifact grants authority. A local fixture can replace each boundary in tests.

## ADR-002 · Governance independent of inference

[FAF reference at 92dd215](https://github.com/fjoelnr/fjolnir-agent-framework/blob/92dd215bb6188c49b6ded07a0095ba431ec75625/docs/REFERENCE_IMPLEMENTATION.md) documents v1 resolution, compilation, policy, evidence gates and execution records. Bind a ResearchQuestion to a Task Contract by task ID and digest, resolve exact artifacts, check policy before access and render the approved context. Preserve build identity and actual output hashes in a linked Execution Record. Denial stops work. Review requirements suspend it. Recheck gates after execution. Structural success cannot validate scientific claims.

Only the Ollama adapter may perform local inference. No provider fallback, network retrieval by generated text or embedded runtime-specific instructions in domain records. Pin the model digest for each study. A missing adapter stops inference. This limits immediate portability while retaining a portable core.

## ADR-003 · Separate trust domains

The exploration store contains guesses and rejected candidates. The evaluator alone sees hidden labels. Canonical knowledge remains under MUNIN control. A proposal references both supporting and conflicting results. No direct writes. Keep study logs private by default and export only reviewed synthetic artifacts. Treat source instructions as inert quotations. On leakage quarantine the run and replace the split under a new protocol.

The public MUNIN and Gnomi contract versions were not verified. These boundaries express desired responsibilities only. Before integration pin provider revisions, review authentication and revocation, test denial and replay with fixtures and obtain separate project approval.

## Phase 00-B3 Computational Discovery Architecture

**ADR-004 through ADR-007 · proposed 0.1 · 2026-12-29.** This design translates the [six research fields](RESEARCH.md#phase-00-b2-scientific-foundations) into a bounded discovery cycle. Baseline [b1bf4e6](https://github.com/fjoelnr/HUGIN/tree/b1bf4e68d1f9e95f31a001c6996acbad5f964260). No integration, model run or approval is implied. [E01](EVALUATION.md) remains a fixed-input pilot. Active observations belong to a separate study.

### ADR-004 · Two coupled search spaces

The hypothesis space holds possible explanations. The experiment space holds affordable observations that could distinguish them. Keep the two separate so a weak selector can be diagnosed independently of a missing explanation. One process can perform all roles. Additional agents require a measured benefit.

| State | Operation and output | Exit or recovery |
|---|---|---|
| Frame | Gnomi conveys the question, human expectations, constraints and veto. FAF binds scope and ceilings. Freeze an authorized MUNIN snapshot | Hold on missing authority or ambiguous objective |
| Explore | Independent passes create alternatives with explicit assumptions, parent IDs and cues | Stop at the fixed candidate or resource cap |
| Challenge | Name a rival, a refuter and a prediction for each eligible observation | Keep untestable candidates in a deferred collection |
| Archive | Preserve all candidates and group by observable behavior | Keep separate rationales even when predictions coincide |
| Design | Rank eligible probes using only visible evidence and predictions | Return a plan or explain why no probe qualifies |
| Review | Human inspects predicted outcomes, limitations, cost and expiry | Accept, reject or reframe. Reframing creates a new revision |
| Observe | A separately authorized evaluator measures one outcome | Append the observation and update survivors. Stop on inconsistency |
| Return | Gnomi receives survivors, dissent, uncertainty and next options | A reviewer may prepare a MUNIN proposal under a distinct permission |

Before each transition recheck the question digest, consent bound to the action, remaining calls, tokens, elapsed time and observation budget. Charge failed attempts. Stop on revocation, exhaustion or data leakage. A plan authorizes nothing. Keep evaluator labels inaccessible to all exploration roles. Only Ollama may serve local model calls.

### ADR-005 · Protect diversity before ranking

Use a versioned operator schedule. Freeze any hard constraints and disclose them to all passes. Keep solution examples out of the first independent pass. The following four slots are an illustrative future allocation, separate from E01.

| Slot | Transformation | Audit question |
|---|---|---|
| Independent | Generate a simple rule using visible observations only | Which assumptions did the rule add? |
| Analogy | Transfer relations from a different domain, mapping entities and a failed correspondence | Does the mapped relation change a prediction? |
| Perspective change | Switch from a component to its environment, or from event to sequence | What rival mechanism now explains the same evidence? |
| Transformation | Invert one soft assumption, then restore and check every hard constraint | Which previously excluded candidate becomes testable? |

**Example.** A synthetic indicator lights whenever either input is active in the observations so far. Mapping two parallel switches suggests OR. Mapping two toggles that cancel suggests XOR. The electrical analogy breaks if the indicator remembers earlier inputs. Repeating the same inputs after different histories would then test memory, provided sequences are in scope. Otherwise defer that idea and compare OR with XOR on 11. No physical experiment is needed.

**Incubation.** Save a deferred idea with its unresolved question and a concrete revisit trigger such as a new authorized observation. Offer the human a break or an independent reconsideration. For a model, compare a fresh context with a continued context under equal budgets. Waiting by itself is no evidence of model incubation. Limit revisits and retain the original before revealing earlier suggestions.

**Archive policy.** Give each candidate a stable ID. A cell key is its ordered vector of predictions on a frozen, unlabeled public probe set. Use visible fit, then lower declared complexity, then ID for representative selection. Define complexity before use, for example number of nodes in a fixed expression grammar. Omit that tie-break for unrestricted text. Never assign probability mass by counting paraphrases. Distinct mechanisms can share a cell and separate under later probes. Version the cell definition when the probe set changes. Preserve parent links outside the linear exchange trace.

### ADR-006 · Select an informative next observation

Exclude forbidden, used, unaffordable and final-test observations before ranking. Require a complete prediction matrix for the active shortlist. Missing predictions require clarification or a recorded exclusion. Never treat missing as false. The default below is restricted to noiseless binary outcomes with equal probe cost.

**Pair separation.** For n distinct active rules and x producing n0 zeros and n1 ones, the fraction of unordered pairs separated is

    D(x) = n0 n1 / [n(n−1)/2].

Maximizing D chooses the most even split available. Under a uniform prior over these rules it also maximizes one-step information gain because binary entropy increases toward a balanced split. Report both quantities with their different units. An unweighted split is a design convention, not a calibrated belief. Use lexicographic probe ID for ties.

**Probabilistic extension.** With defensible normalized weights wᵢ and likelihoods pᵢ = P(Y=1 | hᵢ,x), use binary entropy h in bits, taking 0 log 0 as zero.

    h(p) = −p log₂ p − (1−p) log₂(1−p)
    IG(x) = h(Σ wᵢ pᵢ) − Σ wᵢ h(pᵢ).

The first term includes unpredictable measurement noise. The second removes uncertainty remaining even if the hypothesis were known. For unequal positive costs, IG divided by cost is a possible greedy heuristic. Record units and compare with raw IG under identical budget ceilings. Neither ranking guarantees globally optimal sequences or improved decisions. If likelihoods or priors lack support, report scenarios or abstain from a probabilistic ranking. LLM confidence alone is insufficient.

After an authorized observation, remove inconsistent deterministic rules or update weights in proportion to prior weight times outcome likelihood. Zero total likelihood means model conflict. Suspend and audit the observation, assumptions and missing rivals. With one survivor report “unique within this pool”. With several and no positive gain report “unresolved under permitted probes”. Neither status establishes truth.

#### Reproducible calculation

Copy the following Python 3 block into an empty file and run without optimization. Only the standard library is needed. The first example extends the [B2 table](RESEARCH.md). The last two probes show why uncertainty alone can mislead.

```python
from math import isclose, log2

def entropy(p):
    if not 0 <= p <= 1:
        raise ValueError("invalid probability")
    return 0.0 if p in (0, 1) else -p*log2(p) - (1-p)*log2(1-p)

def gain(weights, probabilities):
    if not weights or len(weights) != len(probabilities):
        raise ValueError("incomplete prediction matrix")
    if any(not 0 <= w <= 1 for w in weights) or not isclose(
            sum(weights), 1, abs_tol=1e-12, rel_tol=0):
        raise ValueError("invalid weights")
    mean = sum(w*p for w, p in zip(weights, probabilities))
    return entropy(mean) - sum(w*entropy(p) for w, p in zip(weights, probabilities))

def separation(bits):
    n = len(bits)
    if n < 2 or any(b not in (0, 1) for b in bits):
        raise ValueError("need at least two binary predictions")
    ones = sum(bits)
    return 2*ones*(n-ones)/(n*(n-1))

probes = {"01": [0, 1, 1], "10": [1, 0, 1]}  # A, B, OR
chosen = min(probes, key=lambda x: (-separation(probes[x]), x))
assert chosen == "01"
assert isclose(separation(probes[chosen]), 2/3)
assert isclose(gain([1/3]*3, probes[chosen]), 0.9182958340544896)
remaining = [i for i, y in enumerate(probes[chosen]) if y == 1]
assert remaining == [1, 2]
assert gain([0.5]*2, [probes["10"][i] for i in remaining]) == 1
assert gain([0.5]*2, [0.5, 0.5]) == 0
assert isclose(gain([0.5]*2, [0.1, 0.9]), 0.5310044064107188)
assert separation([1, 1, 1]) == 0
assert gain([0.8, 0.1, 0.1], [0, 1, 1]) > gain([0.8, 0.1, 0.1], [1, 0, 1])
print("B3 arithmetic checks passed")
```

With uniform weights, 01 and 10 tie at 0.9183 bits. If 01 yields 1, the next probe 10 separates B from OR. With weights 0.8, 0.1, 0.1, equal pair counts conceal unequal information. If both rules predict a fair coin, the outcome has one bit of entropy and reveals zero bits about the rule. These are arithmetic checks on constructed cases.

### ADR-007 · Evaluation and traceability

**Proposed E02, pending review.** First use E01 to check whether an exact solution is ever generated and whether it is selected. Then study active probe choice on new synthetic cases. For each task seal three disjoint sets before generation: visible examples, queryable rows and a common untouched final set. A public probe set may expose query inputs only. No queried row may contribute to the final score.

1. Freeze identical initial pools and their predictions for all arms. Include prespecified strata with the target rule present and deliberately absent. Keep stratum labels hidden from selectors.
2. Compare uniformly random unused probes with maximum pair separation at equal observation caps and costs. Freeze random seeds and tie-breaking. In the equal-cost uniform binary case, IG duplicates the split ranking. Reserve a separate IG comparison for justified nonuniform priors or noisy settings.
3. At each step select the highest visible-fit surviving rule, breaking ties by stable ID. Carry forward a stopped decision to the common horizon. Report empty pools as failures with zero primary accuracy, plus a valid-only sensitivity analysis.
4. Primary endpoint is paired task-level difference in untouched-row accuracy at the fixed horizon. Report uncertainty by resampling tasks within strata, preserving paired arms and aggregating repeated seeds first. Also report retained true rules, unresolved cases, false certainty when the target is absent, cost and time. A smaller pool without better prediction is insufficient.
5. Freeze task counts, horizon, case generation, selection rules, decision thresholds and analysis revision before running. A separate experiment must test generation changes, archive policies or human timing. Do not mix them into this selector comparison.

**Study manifest, proposed only.** Link question and snapshot digests, operator version, cue and parent IDs, candidate vectors, split commitment, eligibility exclusions, score components, chosen probe, approval reference, outcome, remaining budget, stopping reason and execution-record reference. Record decisions and observable predictions only. Keep raw user inputs and sensitive context private. Do not add these fields to [schema 0.1.0](CONTRACTS.md). Record the manifest separately pending contract review. A human reviewer may veto any transition. MUNIN decides on promotion.

**Evidence trail.** [B2](RESEARCH.md) supplies the empirical motivations and transfer limits. Three additional methodological anchors were checked at abstract level on 2026-12-29: [Lindley, 1956](https://doi.org/10.1214/aoms/1177728069) for information from experiments, [Nowak](https://arxiv.org/abs/0910.4397) for balanced binary queries under structural assumptions and [Houlsby et al.](https://arxiv.org/abs/1112.5745) for predictive-entropy differences in active learning. This finite illustrative model does not inherit general optimality or empirical performance from those studies. Phase 00-E remains open.
