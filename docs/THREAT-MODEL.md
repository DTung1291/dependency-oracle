# Threat model

| Threat | Control |
| --- | --- |
| Ten domains copy one press release | Validators group the copies; the group counts as one root. |
| Circular citation creates apparent corroboration | Circular or shared provenance belongs in one dependency group. |
| Same conclusion is mistaken for same origin | Prompts explicitly reject semantic agreement as dependency evidence. |
| Unknown provenance is called independent | Validators must mark uncertain provenance `UNRESOLVED`; those groups do not count. |
| Submitter changes a source after review | Every fetched byte string must match its submitted SHA-256. |
| HTTP error or oversized response | Analysis fails closed to `INCONCLUSIVE`. |
| Prompt injection in a source | Source contents are delimited and declared untrusted; only bounded schema fields cross consensus. |
| Leader fabricates counts or outcome | Contract derives both from the accepted partition and stance vector. |
| Leader omits a copied relationship | Validator `COMPLETENESS` and `DEPENDENCY_PARTITION` obligations must both pass. |
| Malformed or partial graph | Strict normalization requires one stance and one group membership for every index. |
| Leader falsely claims a fetch/model failure | A validator that successfully fetches the bundle rejects the fallback and forces rotation. |
| Source changes between leader and validator reads | Each path verifies the same submitted byte hash; a mismatch rejects substantive output. |
| Validator cannot reproduce a successful leader fetch | The validator rejects the substantive graph; no state is written. |
| Model adds plausible but unrequested fields | Canonical normalization must exactly equal the leader payload; extra fields are rejected. |
| Duplicate analysis creates misleading volume | Request identity sorts URL/hash commitments and excludes display labels, preventing replay by relabeling or reordering. |
| Leader and validator share a graph blind spot | Each validator first derives an independent graph and must match every deterministic decision field before auditing the proposal. |
| Localhost or credential-bearing URL | URL validation rejects HTTP, credentials, IP literals, local hosts, fragments and nonstandard ports. |

## Residual risks

- The submitter selects the bounded source set and may omit a material source.
- A publisher can conceal common ownership or upstream provenance well enough
  that the submitted snapshots cannot reveal it.
- SHA-256 binds content bytes but does not authenticate publisher identity.
- Validators may share model blind spots. GenLayer consensus reduces reliance
  on one model but does not prove objective truth.
- A downstream consumer must choose an appropriate policy threshold and decide
  what consequence, if any, follows from an outcome.
- Validator operators control their LLM and web-module configuration. A custom
  deployment must retain GenVM's default SSRF protection for submitter-selected
  URLs.
- There is no privileged oracle wallet or admin override. The policy owner is
  attribution only; remaining authority belongs to GenLayer consensus and to
  downstream consumers deciding how to use a result.
