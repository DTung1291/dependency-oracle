# State model

## Policies

Policies are immutable records containing:

- creator address;
- display name;
- required independent-root threshold, from 2 through 5;
- maximum accepted sources, from the threshold through 8;
- content-derived policy hash and creation timestamp.

Changing a threshold means creating a new policy, preserving the interpretation
of every existing analysis.

## Analyses

Each accepted consensus transaction appends one analysis containing its full
request identity, public source commitments, semantic graph, deterministic
metrics and outcome. No update or delete method exists.

```text
UNSEEN --analyze--> CONSENSUS
                       |
            +----------+----------+
            |                     |
       graph accepted         graph rejected
            |                     |
            v                     v
        APPENDED              NO WRITE
```

Reproduced fetch/hash failures may append only an `INCONCLUSIVE` analysis.
Leader-only model or fetch failure is rejected before any write.

## Invariants

1. A dependency graph partitions every source exactly once.
2. `INDEPENDENT` groups contain exactly one source.
3. `SHARED_ORIGIN` groups contain at least two sources.
4. `UNRESOLVED` groups never count as independent roots.
5. One group contributes at most one supporting and one contradicting root.
6. Only contract code derives counts, outcome and `safe_to_rely`.
7. Only `CORROBORATED` can set `safe_to_rely=true`.
8. A policy, claim and evidence bundle can be analyzed only once; changing
   labels or source order does not create a new request identity.
9. Analyses and policies are append-only.
10. Non-success fetches and hash mismatches cannot produce a substantive result.
