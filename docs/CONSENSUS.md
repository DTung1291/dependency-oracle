# Consensus protocol

DependencyOracle uses custom leader/validator adjudication because the leader
must propose a structured provenance graph while validators must verify that
specific graph, not generate unrelated prose.

## Leader obligations

The leader independently fetches every submitted URL and requires:

1. HTTP 200;
2. no source larger than 16,000 bytes;
3. no bundle larger than 64,000 bytes;
4. exact SHA-256 equality with the submitted commitment.

It then returns one stance for every source and a group partition covering each
source index exactly once. Sources sharing a citation chain, copied wording,
syndication feed, press release or upstream report belong in one group.

`UNRESOLVED` is required when the bounded evidence cannot establish whether a
source has its own origin. Semantic similarity alone is not a dependency and
agreement alone is not independence.

## Validator obligations

Every validator re-fetches and re-hashes the complete bundle. Before seeing the
leader graph in an audit prompt, it independently derives its own normalized
graph and requires exact agreement on the deterministic decision fields:
outcome, supporting roots, contradicting roots, unresolved groups and
`safe_to_rely`. Labels and explanatory prose may differ.

Only after that comparative gate passes does the validator audit the leader
graph against four obligations:

- `SOURCE_STANCES`: each stance accurately describes how the source bears on
  the claim;
- `DEPENDENCY_PARTITION`: every source occurs once and provenance-linked
  sources are grouped together;
- `ROOT_INDEPENDENCE`: singleton independent roots have no concrete dependency
  signal, shared-origin groups have a defensible common origin, and uncertainty
  is not promoted to independence;
- `COMPLETENESS`: no obvious copying, citation or upstream origin is omitted.

All four checks must equal `SUPPORTED`. A decision mismatch, unsupported check or malformed check
rejects the transaction before state is written.

## Deterministic derivation

The model never sets root counts or the final outcome. After consensus accepts
the graph, contract code counts at most one supporting and one contradicting
root per resolved group. `UNRESOLVED` groups count toward neither threshold.

This prevents a source cluster from inflating confidence regardless of how many
copies it contains.

## Failure path

Web and hash failures are normalized to a bounded report. Validators accept
that fail-closed path only when their own fetch also fails. If a validator can
retrieve and verify every committed byte, a leader-only fetch or model fallback
is rejected so consensus can rotate. Any accepted failure record derives only
`INCONCLUSIVE`, with zero trusted roots and `safe_to_rely=false`.
