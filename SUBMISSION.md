# Intelligent Contracts submission

## Title

DependencyOracle — provenance-adjusted corroboration

## Notes / Description

DependencyOracle is a reusable GenLayer primitive that asks how many independent information roots support a claim—not how many pages repeat it. Callers submit a policy, claim and SHA-256-bound HTTPS snapshots. A leader classifies each source’s stance and proposes a provenance graph; validators independently fetch the same bytes and audit source stance, dependency partition, root independence and completeness. Deterministic logic then stores CORROBORATED, CONTRADICTED, DISPUTED, INSUFFICIENT or INCONCLUSIVE, with root counts and a safe_to_rely flag. Mirrors, syndication, circular citation and shared upstream reports count as one root. Fetch, hash or malformed-output failures fail closed. The repository includes a deployable single-file contract, 22 focused tests, consensus/state/threat-model documentation, reusable integration guidance, replay manifests and finalized Studio evidence for independent-root corroboration, shared-origin deduplication and HTTP-failure handling.

## Evidence

- Repository: https://github.com/DTung1291/dependency-oracle
- Contract: https://explorer-studio.genlayer.com/address/0x62A81A4c8b4c98DfF26db2003d3Bd4ED728fae41
- Corroborated analysis: https://explorer-studio.genlayer.com/tx/0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9
- Shared-origin analysis: https://explorer-studio.genlayer.com/tx/0x8cb83f295ee2363a320a16406c18feafc4bb551461dbe032ad7e5408115a113f
- Fail-closed analysis: https://explorer-studio.genlayer.com/tx/0xc7de50377a9725e3992e2635a889ad5d498017b7feb55d3a8273e7249f2d9571
