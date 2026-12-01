# Engineering decisions

## D-001 — Independence, not truth, is the primitive

The contract does not claim to fact-check the world. It determines how many
distinct information roots the submitted snapshots expose and how those roots
bear on a claim. This narrower boundary is more reusable and testable.

## D-002 — The leader proposes; validators audit

Independent models may produce different group labels or prose. A leader
therefore proposes one graph and validators evaluate four named proof
obligations against that graph. This keeps the equivalence surface explicit.

## D-003 — Hash-bound web snapshots

Mutable articles can change between validator reads. Every source is bound to
the SHA-256 of its exact response bytes. A mismatch produces no substantive
outcome.

## D-004 — Root counts are derived

Models provide source stances and dependency groups, never counts, thresholds,
outcomes or `safe_to_rely`. Those fields are deterministic consequences of the
accepted graph.

## D-005 — Unknown independence has zero weight

Unresolved provenance is not evidence of independence. An `UNRESOLVED` group
is visible in state but contributes to neither supporting nor contradicting
thresholds.

## D-006 — No frontend in the contract repository

The artifact is deliberately a standalone Intelligent Contract primitive.
Documentation demonstrates integration without turning the submission into a
product or app.

## D-007 — Independent decision gate before proposal audit

Validators first derive a graph without the leader proposal in their prompt.
The deterministic decision fields must match before a second prompt audits the
leader's exact graph. This reduces correlated deference while allowing harmless
differences in labels and prose.

## D-008 — Evidence identity excludes presentation metadata

Request identity sorts URL/hash commitments and excludes labels. Reordering or
relabeling the same committed evidence cannot manufacture additional analyses.
Labels are also omitted from LLM prompts, so presentation metadata cannot steer
semantic judgment.
