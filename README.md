# DependencyOracle

**Provenance-adjusted corroboration for claims backed by public sources.**

[![contract-ci](https://github.com/DTung1291/dependency-oracle/actions/workflows/ci.yml/badge.svg)](https://github.com/DTung1291/dependency-oracle/actions/workflows/ci.yml)

Repetition is not corroboration. Five articles can appear to confirm a claim
while all five copy one press release, repeat one wire story, or cite each
other in a circle. Conventional source-counting oracles turn that amplification
into false confidence.

DependencyOracle asks a different question: **how many independent information
roots actually support the claim?** A GenLayer leader proposes a dependency
partition and source stances. Validators independently fetch the same
hash-bound bytes and audit the graph. The contract then derives the root counts
and outcome deterministically.

This is a standalone primitive, not a fact-checking application. Prediction
markets, insurance contracts, governance systems, reputation protocols and
agent workflows can consume its stored result without inheriting an operator's
manual source count.

> Seven copies of one origin are one root, not seven witnesses.

## Live deployment

The hardened contract and its earlier consensus traces are public on GenLayer Studio:

| Artifact | Link |
| --- | --- |
| Hardened contract | [`0x2822…D7a4`](https://explorer-studio.genlayer.com/address/0x2822D556B994261C557a45c6113161F1206aD7a4) |
| Hardened deployment | [`0xdf57…af74`](https://explorer-studio.genlayer.com/tx/0xdf574742e65608773723e7c8eb8f1add03a6c9ce5fa4b9750859c5f3cf1caf74) |
| Reference v1 contract | [`0x62A8…ae41`](https://explorer-studio.genlayer.com/address/0x62A81A4c8b4c98DfF26db2003d3Bd4ED728fae41) |
| Independent roots | [`CORROBORATED`](https://explorer-studio.genlayer.com/tx/0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9) |
| Mirrored origin | [`INSUFFICIENT`](https://explorer-studio.genlayer.com/tx/0x8cb83f295ee2363a320a16406c18feafc4bb551461dbe032ad7e5408115a113f) |
| Source unavailable | [`INCONCLUSIVE`](https://explorer-studio.genlayer.com/tx/0xc7de50377a9725e3992e2635a889ad5d498017b7feb55d3a8273e7249f2d9571) |

See [deployment evidence](docs/DEPLOYMENT-EVIDENCE.md) for immutable source
binding, exact outcomes and replay manifests.

## Why this needs semantic consensus

Cryptographic hashes prove which bytes were evaluated, but cannot determine
whether two differently worded pages originate from the same report. Domain
names do not establish independence either: syndication and citation laundering
cross domain boundaries.

The contract combines two boundaries:

- **Semantic:** validators judge stance, copying, citation, syndication,
  paraphrase, circular citation and shared upstream origin.
- **Deterministic:** URL safety, content hashes, graph partition invariants,
  threshold arithmetic, deduplication and state writes.

Validators do not merely repeat the leader's verdict. They proof-audit four
explicit obligations: source stances, dependency partition, root independence
and completeness.

## Consensus flow

```text
claim + immutable policy + SHA-256-bound source snapshots
                         |
                         v
         leader fetches and verifies exact bytes
                         |
                         v
       stance vector + dependency group proposal
                         |
                         v
       validators independently fetch exact bytes
                         |
                         v
       independently derive decision metrics
                         |
                         v
     compare metrics + four-obligation graph audit
                         |
              +----------+----------+
              |                     |
         all supported         any unsupported
              |                     |
              v                     v
   deterministic root count    no state write
```

Fetch or hash failures reproduced by validators can only produce an explicit
`INCONCLUSIVE` record. A leader-only fetch or model failure is rejected so
consensus can rotate; it cannot become corroboration.

## Outcomes

| Outcome | Deterministic meaning |
| --- | --- |
| `CORROBORATED` | Supporting independent roots meet the policy threshold and no root contradicts. |
| `CONTRADICTED` | Contradicting independent roots meet the threshold and no root supports. |
| `DISPUTED` | At least one independent root supports and another contradicts. |
| `INSUFFICIENT` | Evidence is valid but resolved roots do not meet a threshold. |
| `INCONCLUSIVE` | Sources or model output could not support a safe graph. |

Only `CORROBORATED` sets `safe_to_rely=true`.

## Public API

Writes:

```python
create_policy(name, min_independent_roots, max_sources) -> policy_id
analyze(policy_id, claim, sources_json) -> analysis_id
```

Views:

```python
get_policy_count() -> int
get_analysis_count() -> int
get_policy(policy_id) -> dict
get_analysis(analysis_id) -> dict
find_analysis(request_hash) -> int
```

Every source must be an exact HTTPS snapshot commitment:

```json
[
  {
    "url": "https://publisher.example/report",
    "sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
    "label": "Publisher report"
  }
]
```

## Repository map

```text
contracts/dependency_oracle.py       deployable single-file contract
tests/test_dependency_oracle.py      deterministic and consensus-boundary tests
docs/CONSENSUS.md                    leader and validator protocol
docs/STATE-MODEL.md                  records, transitions and invariants
docs/THREAT-MODEL.md                 adversaries and residual trust
docs/TEST-MATRIX.md                  security and invariant coverage
docs/REUSE-GUIDE.md                  downstream integration patterns
docs/DEPLOYMENT-EVIDENCE.md          live proof template
SECURITY.md                          authority boundary and reporting
DECISIONS.md                         engineering rationale
```

## Verify locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
./scripts/check.sh
```

The suite covers independent corroboration, source laundering, contradicting
roots, unresolved provenance, exact graph partitions, malformed leader output,
validator rejection, URL constraints, hash mismatch, HTTP failure,
leader/validator fetch races, mutable responses, exhaustive safe-outcome
derivation, relabel/reorder-resistant deduplication, independent validator
judgment and prompt-injection boundaries.

## Hard boundaries

- The result establishes consensus over the submitted bounded snapshots, not
  universal truth.
- SHA-256 binds bytes; it does not prove publisher identity or authenticity.
- Source independence is a semantic judgment and can remain unresolved.
- Submitters choose the source set; omission of relevant sources remains
  visible but cannot be fully prevented by this primitive.
- The first release stores no funds and performs no automatic settlement.

## License

MIT
