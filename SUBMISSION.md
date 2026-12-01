# Intelligent Contracts submission

## Title

DependencyOracle — provenance-adjusted corroboration

## Notes / Description

DependencyOracle is a reusable GenLayer primitive that asks how many independent information roots support a claim—not how many pages repeat it. Callers submit a policy, claim and SHA-256-bound HTTPS snapshots. A leader proposes source stances and a provenance graph. Validators fetch the same bytes, independently derive decision metrics, then audit the leader for stance, partition, root independence and completeness. Deterministic logic stores CORROBORATED, CONTRADICTED, DISPUTED, INSUFFICIENT or INCONCLUSIVE with root counts and safe_to_rely. Mirrors, syndication, circular citation and shared reports count as one root. Fetch, hash, metric disagreement or malformed output fails closed. Labels cannot steer LLMs or bypass dedupe. The repository includes a deployable contract, 29 focused tests, security/consensus/state documentation, integration guidance, replay manifests and finalized Studio evidence for corroboration, origin deduplication and failure handling.

## Evidence

- Repository: https://github.com/DTung1291/dependency-oracle
- Hardened contract: https://explorer-studio.genlayer.com/address/0x2822D556B994261C557a45c6113161F1206aD7a4
- Hardened deployment: https://explorer-studio.genlayer.com/tx/0xdf574742e65608773723e7c8eb8f1add03a6c9ce5fa4b9750859c5f3cf1caf74
- Reference v1 contract: https://explorer-studio.genlayer.com/address/0x62A81A4c8b4c98DfF26db2003d3Bd4ED728fae41
- Corroborated analysis: https://explorer-studio.genlayer.com/tx/0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9
- Shared-origin analysis: https://explorer-studio.genlayer.com/tx/0x8cb83f295ee2363a320a16406c18feafc4bb551461dbe032ad7e5408115a113f
- Fail-closed analysis: https://explorer-studio.genlayer.com/tx/0xc7de50377a9725e3992e2635a889ad5d498017b7feb55d3a8273e7249f2d9571
