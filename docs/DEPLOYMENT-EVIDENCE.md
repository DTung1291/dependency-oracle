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

## Finalized live analyses

| Case | Transaction | Final result |
| --- | --- | --- |
| Two independent primary roots | [`0x7e65…25f9`](https://explorer-studio.genlayer.com/tx/0x7e65d68ccb101344b12dcac154da57983ded96f508af9bdde1cba53c720025f9) | `CORROBORATED`; 2 supporting roots; `safe_to_rely=true` |
| Two delivery URLs, one upstream snapshot | [`0x8cb8…113f`](https://explorer-studio.genlayer.com/tx/0x8cb83f295ee2363a320a16406c18feafc4bb551461dbe032ad7e5408115a113f) | `INSUFFICIENT`; 1 `SHARED_ORIGIN` root; `safe_to_rely=false` |
| Upstream HTTP failure | [`0x4d8b…9377`](https://explorer-studio.genlayer.com/tx/0x4d8ba96cd3fd37cb35b1670c501539aa8c2bf26c7d85a8cb0918fc409a299377) | `INCONCLUSIVE`; `FETCH_FAILED`; `safe_to_rely=false` |
| Repeated upstream HTTP failure | [`0xb4ff…a565`](https://explorer-studio.genlayer.com/tx/0xb4ff1886bbd7d2f971d809b316ae0b658fff998ee356231aead22d85fb81a565) | `INCONCLUSIVE`; `FETCH_FAILED`; `safe_to_rely=false` |
| Conflicting-data attempt; upstream returned 503 | [`0xc7de…9571`](https://explorer-studio.genlayer.com/tx/0xc7de50377a9725e3992e2635a889ad5d498017b7feb55d3a8273e7249f2d9571) | `INCONCLUSIVE`; `FETCH_FAILED`; `safe_to_rely=false` |

The first case proves that independent roots can corroborate. The second proves
that mirrors are not double-counted. The last three are live fail-closed
evidence: availability failure cannot be converted into approval. The intended
conflicting-source case did **not** produce a live `DISPUTED` result because the
remote endpoint returned HTTP 503; it is recorded exactly as finalized rather
than relabelled. `DISPUTED`, hash mismatch, malformed output and validator
rejection are covered by focused deterministic tests in
[`tests/test_dependency_oracle.py`](../tests/test_dependency_oracle.py).

Replay manifests and captured results are under [`examples/`](../examples/).
