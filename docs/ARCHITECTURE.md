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
