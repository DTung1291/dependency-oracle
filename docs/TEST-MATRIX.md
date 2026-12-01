# Security and invariant test matrix

| Boundary | Focused check | Expected result |
| --- | --- | --- |
| Source commitment | Hash mismatch | `INCONCLUSIVE`, never approval |
| Web availability | HTTP error | `INCONCLUSIVE`, no LLM call |
| Temporal consistency | Leader fails, validator later fetches | Validator rejects fallback; no write |
| Temporal consistency | Leader succeeds, validator later fails | Validator rejects substantive graph; no write |
| Mutable content | Bytes change between leader and validator | Hash check rejects; no write |
| Output schema | Missing, malformed or extra leader fields | Validator rejects; no write |
| Graph integrity | Missing or overlapping members | `MODEL_OUTPUT_INVALID` |
| Provenance | Many copies of one upstream source | One root; below threshold |
| Uncertainty | Unresolved origin | Zero root weight |
| Adversarial content | Prompt-injection wording in evidence | Evidence remains explicitly untrusted |
| Validator audit | Any named obligation unsupported/missing | No state write |
| Independent judgment | Validator derives different decision metrics | No state write |
| Outcome derivation | Every two-root stance pair | Only two supporting roots are safe |
| Replay | Same evidence relabeled or reordered | Duplicate rejected and discoverable |
| URL input | HTTP, credentials, local/IP hosts, bad ports | Request rejected before nondeterminism |

Run the complete suite and GenVM lint/schema verification with:

```bash
./scripts/check.sh
```

The same command runs from a clean checkout in the repository's read-only
GitHub Actions workflow on every push to `main` and every pull request.

The tests use a deterministic local GenLayer boundary mock. Public Studio
transactions in [`DEPLOYMENT-EVIDENCE.md`](DEPLOYMENT-EVIDENCE.md) complement
them with full-consensus execution traces; neither is presented as a substitute
for the other.
