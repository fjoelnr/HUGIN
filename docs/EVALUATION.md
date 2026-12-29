# E01 · locked-budget rule induction · draft 0.1

**Status:** prospective protocol for P00-E review. No registration, inference or empirical findings. Freeze a tagged revision and timestamped manifest before collecting outcomes. Changes thereafter require a new version and deviation log.

## Question and cases

Does a fixed sequence of rival-generating prompts improve held-out prediction over independent sampling? Primary contrast C minus B. A is a descriptive cost baseline. This tests a prompt package, without isolating an individual operator.

The synthetic world has four binary inputs a,b,c,d ordered from most to least significant, rows 0 through 15. Use four target families in order: a AND b, a OR (b AND c), IF a THEN b ELSE c, and at least three true inputs. For each family generate two development and six test tasks. An independent custodian chooses a secret 32-byte seed, publishes its SHA-256 commitment and keeps labels isolated until all outputs are locked.

For replay use CPython 3.12.16 random.Random seeded with the integer value of SHA-256 of ASCII seed hex (lowercase), a slash and decimal counter starting at 0. For each attempt shuffle [0,1,2,3], then draw four randrange(2) flips, then sample eight distinct indices from range(16). Apply the permutation to the input tuple, complement positions with flip 1, then evaluate the target. Reject repeated full tables globally and splits missing either class on either side. Increment counter on every attempt. Fill development first then test, family order within each split. Abort after 10000 attempts. Release seed, generator revision, case hashes and split after scoring. Held-out tasks share families with development. No family-transfer inference.

## Fixed inputs and budgets

Expose only the eight visible rows in increasing order and this instruction to a fresh context. Never include family, hidden labels, source code, other tasks or test feedback.

> Infer the deterministic binary output from these examples. Return a JSON array with exactly K strings of 16 bits each, in input order 0000 to 1111. No explanation.

Append one line per example as four input bits, equals sign, output bit. Replace K as below. Append the indicated cue after the rows.

| Arm | Calls | Cue |
|---|---|---|
| A | One, K=4 | Propose four plausible tables. |
| B | Four independent, K=1 | Propose one plausible table. |
| C | Four independent, K=1 | In order use one cue per call from the list below. |

1. Prefer a simple combination of inputs.
2. Consider a conditional exception.
3. Reverse an apparent regularity and seek a rival that fits.
4. Consider a threshold over several inputs.

Use the same pinned Ollama build, local model digest, tokenizer, template, hardware and context 4096. Temperature 0.7, top_p 0.9, no tools, no history, no retries. Freeze all remaining options and exact rendered prompt hashes. Three repetitions per task with base seeds 101, 211, 307 plus zero-based call index. Rotate ABC, BCA, CAB by (task index + repetition index) modulo three. Run serially after one development warm-up. Cap output at 512 tokens for A or 128 per call for B/C, total input plus output at 2048 per arm-task-repeat and wall time at 120 seconds per arm-task-repeat. Preflight inputs with the tokenizer, halt before testing if ceilings cannot fit. Equal ceilings allow different realized costs. Report prompt tokens, generated tokens, elapsed seconds, timeouts and peak memory. Maximum 648 test calls. Any malformed array, missing call or overrun fails that arm-task-repeat. No partial salvage.

## Scoring and interpretation

Concatenate in call order. Select highest visible accuracy, first on ties. Primary score is selected accuracy over eight hidden rows. Secondary diversity is distinct full tables divided by four. This counts behavior, irrespective of wording. Score failures zero for both and report valid-only sensitivity. Also report fraction of sets containing an exact hidden solution to distinguish generation from selection. Score constant-majority visible prediction (tie zero) as a calibration reference.

Average repetitions within each task. Report paired task differences, family means, raw counts and a percentile 95% interval by sampling six task IDs with replacement within each family, keeping all arms paired, 10000 draws with Python Random(701), sorted zero-based positions 249 and 9749. This interval is conditional on four families. No significance fishing or treating repeated calls as independent tasks. A candidate for replication requires mean gain ≥0.05, lower interval bound above zero, no higher failure rate and no loss of mean diversity. These are proposed practical thresholds. Otherwise publish null, adverse or mixed outcomes. Never claim discovery from this pilot.

## Separate follow-up designs

- Evidence timing: randomize identical source packets before ideation versus after initial generation. Hold final review budget fixed. Two blinded readers independently split factual claims and check each locator. Report unsupported or contradicted assertions divided by all factual assertions, with zero denominator recorded as unavailable. E01 emits tables only, so this measure does not apply there.
- Co-creation: consented participants solve counterbalanced matched problems under human-only, model-only and human-plus-model conditions. Equal time, same model ceiling where used. Randomize order, avoid repeated cases per person, record opted-in edits, rejections and abstentions. Compare paired outcomes against both baselines and measure overlap of mechanism categories across participants. Freeze sample size from pilot variance before recruitment.
- Blind two independent reviewers to condition and randomize presentation. Rate each of usefulness, feasibility, testability and corpus-relative originality from 0 to 2. Zero means no actionable benefit, impossible resources, no refuter or known equivalent respectively. Two means decision-changing, within budget, explicit discriminating test or distinct mechanism. One denotes partial fulfillment. Mark unresolved evidence separately. Report raw ratings, agreement and weighted kappa per dimension before third-reader adjudication.

## Offline check

With Python 3.12.16 and jsonschema 4.26.0 as the checked environment, run from the repository root:

    python tools/check.py

The checker tests schema structure, a synthetic chain, invalid messages, selection, ties, diversity and failure scoring. Generator, inference harness, budget enforcement and statistical analysis remain Phase 01 work. Before launch independently verify split isolation, digest replay, failure handling and the frozen manifest. Retain raw synthetic responses, error status, environment, timings, configuration, score tables and exclusions for independent recomputation after disclosure review.

Run `python tools/design_probe.py` for a feasibility check with a public all-zero seed. It produced 32 unique tasks in 39 attempts. Use an independent secret seed for the actual test split. Discard a seed before freezing if any test table with its visible row set exactly matches a public probe case.
