# Security

DependencyOracle is an append-only evidence primitive. It does not custody
funds, transfer assets, call downstream contracts, or expose an administrator
that can rewrite policies or analyses.

## Security properties

- Every source is HTTPS-only and bound to the SHA-256 of the exact response
  bytes independently fetched by the leader and validators.
- Submitter labels are presentation metadata: they neither affect request
  identity nor enter an LLM prompt.
- Non-200 responses, oversized bodies, hash mismatches and malformed model
  output cannot produce `CORROBORATED`.
- Validators independently derive decision metrics from the submitted bytes,
  then audit the leader graph rather than only checking its output schema.
- The accepted model graph cannot set counts, outcomes or `safe_to_rely`;
  contract code derives them deterministically.
- Only `CORROBORATED` sets `safe_to_rely=true`.
- Policies and analyses have no update or delete path.
- The pinned GenVM runner and generated ABI schema make the execution surface
  reproducible.

GenVM's [default web module](https://docs.genlayer.com/validators/genvm-configuration#advanced-web-module)
applies its own SSRF guard to non-global addresses.
The contract additionally rejects plaintext HTTP, credentials, IP literals,
localhost-style names, fragments and nonstandard ports. Deployments using a
custom validator web configuration must not bypass GenVM's SSRF guard for
untrusted submitter-selected hosts.

## Authority and trust boundary

There is no oracle wallet, owner override, pause key or privileged settlement
role. A policy's `owner` is attribution only. Any account may create a policy
or request analysis, while every accepted semantic result remains subject to
the validator committee selected by GenLayer consensus.

Remaining authority sits outside this contract:

- validator operators select supported LLMs and web-module configuration;
- source publishers control availability and may change content, which causes
  a hash mismatch or fetch failure rather than approval;
- submitters choose the bounded source set and may omit relevant evidence;
- downstream consumers choose whether and how to act on a stored result.

Consumers must inspect `basis_status`, policy threshold, root counts and
`safe_to_rely`. The existence of an analysis record is never approval.

## Reporting

Please open a private GitHub security advisory for vulnerabilities. Include a
minimal reproduction, affected commit and expected impact. Do not include
secrets or personal data in public issues.
