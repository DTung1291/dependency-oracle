# Deployment evidence

The contract below was finalized with full consensus in GenLayer Studio. The
source file hash and Git commit bind the public repository to the deployed
artifact. Live analysis cases are deliberately tracked separately so a source
deployment is never presented as proof of semantic outcomes.

## Required immutable evidence

| Field | Value |
| --- | --- |
| Network | GenLayer Studio |
| Contract address | [`0x62A81A4c8b4c98DfF26db2003d3Bd4ED728fae41`](https://explorer-studio.genlayer.com/address/0x62A81A4c8b4c98DfF26db2003d3Bd4ED728fae41) |
| Deployment transaction | [`0x67bb33b7736b0b59355e5af9ac06d37d5080696c74f975c78d388847d1bd8415`](https://explorer-studio.genlayer.com/tx/0x67bb33b7736b0b59355e5af9ac06d37d5080696c74f975c78d388847d1bd8415) |
| Deployed source commit | [`48d52146b858da1a17e11a36b17121977afa8b75`](https://github.com/DTung1291/dependency-oracle/tree/48d52146b858da1a17e11a36b17121977afa8b75) |
| Contract source SHA-256 | `dcae42912e0bf8052f133bf004b0a165b4da1abfcfc39407a54f5a2f7e4b7100` |
| Deployment status | `ACCEPTED` |
| Baseline read | `get_policy_count() -> 0` immediately after deployment |
| Policy transaction | [`0xe9036c2f4b4291fb24f9fda0714fd25d20f31ec21e6b022548ba2b2692c24ea5`](https://explorer-studio.genlayer.com/tx/0xe9036c2f4b4291fb24f9fda0714fd25d20f31ec21e6b022548ba2b2692c24ea5) |
| Policy verification | `get_policy_count() -> 1` on Finalized state |
| Independent-roots analysis | [`0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9`](https://explorer-studio.genlayer.com/tx/0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9) |

## Required live cases

1. **Finalized:** NASA GISTEMP and NOAA were classified as two independent
   primary roots. Both support the bounded claim, producing `CORROBORATED`,
   `supporting_roots = 2`, `contradicting_roots = 0`, and
   `safe_to_rely = true`. Three validators agreed; two became idle after
   quorum. See [`examples/live-independent-2023.json`](../examples/live-independent-2023.json).
2. Multiple copies of one origin remain `INSUFFICIENT`.
3. One supporting and one contradicting root produce `DISPUTED`.
4. A changed source snapshot produces `INCONCLUSIVE`.

Until each case is finalized, it remains an explicit verification target and
must not be described as completed evidence.
