# Reuse guide

DependencyOracle is intended as a decision input for other systems.

## Prediction market

Require `CORROBORATED` and a chosen minimum of independent roots before a
market accepts evidence for one outcome. Route `DISPUTED` and `INCONCLUSIVE` to
refund or appeal instead of guessing.

## Parametric insurance

Use separate primary feeds as submitted snapshots. A cluster of news articles
repeating one agency report will count once rather than satisfying the policy
threshold by volume.

## Governance

Before a DAO acts on a public claim, query `safe_to_rely`. Preserve the analysis
ID in proposal metadata so voters can inspect the exact source graph.

## Agent workflows

An autonomous agent can require a policy-specific corroboration receipt before
executing an irreversible action. The agent should treat `DISPUTED`,
`INSUFFICIENT`, and `INCONCLUSIVE` as non-approval states.

## Integration rule

Consumers should read the stored `outcome`, threshold, counts, source
commitments and `basis_status`. Never infer approval merely because an analysis
record exists.

## High-assurance integration profile

The open primitive cannot discover evidence a submitter deliberately omitted or
cryptographically prove who controls a publisher. A higher-assurance consumer
should therefore add application-level admission rules:

1. publish a reproducible source-selection rule before analysis;
2. require an allowlist of authoritative publisher hosts or signed source
   artifacts where signatures exist;
3. preserve a challenge window for omitted or misattributed evidence;
4. accept only `CORROBORATED` with the required independent-root threshold;
5. treat publisher identity and validator runtime configuration as separate
   attestations rather than inferring either from the oracle result.

These controls reduce selection and identity risk without pretending that a
general-purpose evidence contract can eliminate them.
