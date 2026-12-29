# HUGIN exchange draft 0.1.0

[JSON Schema 2020-12](../contracts/hugin.schema.json) validates one artifact. [Synthetic example](../contracts/example.json) is a complete linear trace of the two-bit example, independent of the four-bit pilot. The [checker](../tools/check.py) enforces order, unique IDs and parent links for this trace. It does not authorize actions or verify source truth.

| Artifact | Producer → recipient | Semantic requirement beyond schema |
|---|---|---|
| ResearchQuestion | Gnomi → HUGIN | Resolve task to approved FAF scope, resources and stop policy |
| EvidenceContext | MUNIN read adapter → HUGIN | Verify snapshot identity, access, source locator and cutoff before use |
| IdeaCandidate | Explorer → archive | Retain a competing explanation and operator |
| Hypothesis | Critic → planner | State assumption and observable refuter on identical conditions |
| ExperimentPlan | Planner → reviewer | Freeze acceptance rule before independent authorization |
| ExperimentResult | Evaluator → reviewer | Bind actual observation to execution record and scope. Failed runs cannot support claims |
| PromotionProposal | Reviewer → MUNIN review queue | Include adverse evidence and scope. No automatic acceptance or dispatch |

A parent is the lowercase SHA-256 of the entire preceding record serialized as UTF-8 compact JSON with recursively sorted keys, unescaped Unicode, no whitespace outside strings and no trailing newline. Use the Python reference serializer in the checker, integer budgets only. Root parent is null. A digest identifies content and provides no authentication. Pin the source snapshot separately by digest in the authorized task manifest. Each sibling can start a separate trace sharing its prefix. Keep a run manifest of all terminal digests so rejected siblings remain visible. Multi-parent merges and signed approvals are outside v0.1.

At ingress reject unknown versions, extra fields, duplicate JSON keys before parsing, missing parents and reused IDs with changed content. Exact replay returns the prior receipt without side effects. Quarantine conflicts. Suspend on expired consent, unavailable snapshot or unmet policy. Return status, artifact ID, reason and remaining budget to Gnomi without raw context. These adapter behaviors are requirements awaiting implementation. The fixture reader assumes trusted JSON. A boolean in a payload can only require review. Authorization must be independently resolved for the specific plan digest, actor, limits and expiry.
