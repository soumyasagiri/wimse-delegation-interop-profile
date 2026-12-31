# Interoperability Profile for Cross-Runtime Agentic Delegation and Execution Provenance

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25639373.svg)](https://doi.org/10.5281/zenodo.25639373)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0006--4109--4033-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0006-4109-4033)

Working draft, conformance test matrix, and executable fixtures for **`draft-ezell-wimse-delegation-interop-profile`** (IETF WIMSE Working Group).

> **Note on Canonical Status:** This repository is the collaborative working workspace for the Internet-Draft. Official versioned submissions and working group milestones are tracked on the [IETF Datatracker](https://datatracker.ietf.org/doc/draft-ezell-wimse-delegation-interop-profile/02/) (current published revision: **`-02`**).

---

## Overview

Autonomous and semi-autonomous agent workflows increasingly delegate across multiple execution runtimes, Model Context Protocol (MCP) tool servers, Agent-to-Agent (A2A) endpoints, and trust boundaries. `draft-ezell-wimse-delegation-interop-profile` defines a deterministic HTTP and JSON interoperability profile over WIMSE workload identities and OAuth 2.0 / DPoP (`RFC 9449`) mechanisms, covering:

* **Canonical Delegation Chains (`Section 2.2`):** Ordered grant chains linked via cryptographic `parent_hash` digests, bounded by `max_depth` and `allow_redelegation`.
* **Monotonic Attenuation & Unenforceable Limits (`Section 3.2`):** Strict subset containment across `authorization_details` and `scope`, signer-versus-holder separation, and fail-closed `503` signaling (`could_not_verify`) when an offline/stateless Policy Enforcement Point (PEP) encounters aggregate constraints (`max_subtree`).
* **Sender-Constrained Proof-of-Possession (`Section 3.3`):** DPoP proof verification binding HTTP method (`htm`), target URI (`htu`), grant hash (`ath`), and key thumbprint (`cnf.jkt`).
* **Single-Use Grant Lifecycle & Ambiguous Retry Recovery (`Section 3.4`):** Atomic three-state tracking (`IN_FLIGHT`, `COMMITTED`, `ABORTED`) decoupling grant redemption from side-effect execution to distinguish confirmed replay (`grant-replayed`), same-request lost-response retries (`operation-in-flight`), cross-request action retries (`action-in-flight`), and pre-dispatch halt reconciliation.
* **Revocation Freshness & Audit Correlation (`Sections 3.5 & 4`):** Strict list age from signed `iat` (`[0, max_status_age)`), separate cache reuse and ordering checks, chain-wide revocation enforcement without hop leakage, and structured Gate Decision Records (`allow`, `policy`, `availability`, `could_not_verify`).
* **MCP Binding Manifests & Drift Logging (`-02`):** Schema-validated MCP binding manifests, RFC 6901 JSON Pointer targeting, tool-definition drift checks, and two-check logging.

## Status (`-02` Shipped / `-03` Next)

* **`-02` Complete:** Published on the [IETF Datatracker](https://datatracker.ietf.org/doc/draft-ezell-wimse-delegation-interop-profile/02/) with PR #16 (conformance fixtures) and PR #17 (`-02` Markdown and RFCXML v3 artifact) merged into `main`. All four `-02` blocker issues (`#9`, `#10`, `#11`, `#13`) are closed.
* **`-03` In Progress:** Wiring the `allow_non_substantive_override` (`false` / `true`) test pair into the Rust conformance suite for the `save_report` typo-correction scenario, and tracking follow-up threads on REHT effect-digest vectors, VAID bundle exchange, and PO-84 fresh-proof verification.

## Interactive Tools

Free, browser-based companion utilities for `draft-ezell-wimse-delegation-interop-profile` are available in the **[webMethodMan Toolbox](https://www.webmethodman.com/p/toolbox)** — no sign-up or server round-trips required.

- **WIMSE Conformance Vector Explorer** — Filter and inspect all 22 positive (`ALLOW`) and negative (`DENY`) fixtures, mutated claims, and expected fail-closed HTTP responses directly from `vectors.json`.
- **Header Size & Wire-Overhead Calculator** — Model `WIMSE-Delegation-Chain` byte budgets against common HTTP 431 proxy and gateway limits (Nginx/Apache, Envoy, AWS ALB, Cloudflare) in Estimator or Exact Paste mode.

---

## Repository Structure

```text
.
├── README.md
├── LICENSE                                  # Dual IETF BCP 78 (draft/) & BSD-3-Clause (conformance/) terms
├── RELATED-WORKS.md                         # Reference implementations, interop trials, and related drafts
├── draft/
│   ├── draft-ezell-wimse-delegation-interop-profile-01.md
│   ├── draft-ezell-wimse-delegation-interop-profile-01.xml
│   ├── draft-ezell-wimse-delegation-interop-profile-02.md
│   └── draft-ezell-wimse-delegation-interop-profile-02.xml
└── conformance/
    ├── schema/
    │   └── fixture.schema.json              # Canonical JSON schema for positive & negative test vectors
    └── fixtures/
        ├── positive/                        # POS-01 through POS-07
        └── negative/                        # NEG-01 through NEG-13 (including NEG-10a/b/c)
```

---

## Selected conformance cases and companion controls

| Case ID | Scenario | Expected Outcome | HTTP Status |
| :--- | :--- | :--- | :--- |
| `POS-01` | Valid attenuated delegation chain with matching `aud`, `parent_hash`, and DPoP proof | `ALLOW` | `200` |
| `POS-02` | Fresh single-use grant transitions `IN_FLIGHT` -> `COMMITTED` once | `ALLOW` | `200` |
| `POS-03` | Post-dispatch lost-response recovery settles via provider reconciliation | `ALLOW` (cached receipt) | `200` |
| `POS-04` | Fresh status within the configured list age limit | `ALLOW` | `200` |
| `POS-04d` | List age `299s`, cache age `279s`, list age limit `300s` | `ALLOW` | `200` |
| `POS-06` | Authorized leaf action | `ALLOW` | `200` |
| `POS-04e` | Both ages `299s`, limit `300s` | `ALLOW` | `200` |
| `NEG-01` | Non-monotonic scope or capability widening | `DENY` (`policy`) | `403` |
| `NEG-02` | Broken or missing `parent_hash` chain link | `DENY` (`policy`) | `403` |
| `NEG-03` | Delegation hop count exceeds `max_depth` | `DENY` (`policy`) | `403` |
| `NEG-04` | Derived child grant when `allow_redelegation` is `false` | `DENY` (`policy`) | `403` |
| `NEG-05` | Target resource URI absent from leaf `aud` | `DENY` (`policy`) | `403` |
| `NEG-06` | Missing/invalid DPoP proof or `cnf.jkt` mismatch | `DENY` (`policy`) | `401` |
| `NEG-07` | DPoP `ath` digest mismatch against leaf grant token | `DENY` (`policy`) | `401` |
| `NEG-08` | Untrusted grant issuer or invalid signature | `DENY` (`policy`) | `401` |
| `NEG-09` | Expired or not-yet-valid grant (`exp` / `nbf`) | `DENY` (`policy`) | `401` |
| `NEG-10a` | Confirmed replay of `COMMITTED` single-use `jti` (`grant-replayed`) | `DENY` (`policy`) | `403` |
| `NEG-10b` | Post-dispatch lost-response retry (`operation-in-flight` / `action-in-flight`) | `HOLD / AMBIGUOUS` | `409` / `503` |
| `NEG-10c` | Pre-dispatch worker halt reconciliation (`ABORTED` + re-auth vs. open ambiguity) | `HOLD / DENY` | `409` / `403` |
| `NEG-11` | Confirmed revocation of root, intermediate, or refreshed leaf (`invalid_token`) | `DENY` (`policy`) | `401` |
| `NEG-12` | Stale status at list age `301s` without a usable refresh | `FAIL-CLOSED` (`availability`) | `503` |
| `NEG-12a` | Stale list with no usable replacement | `FAIL-CLOSED` (`availability`) | `503` |
| `NEG-12h` | List age `300s` at the strict limit, cache age `280s`, no usable refresh | `FAIL-CLOSED` (`availability`) | `503` |
| `NEG-13` | Unenforceable aggregate constraint (`max_subtree`) at offline/stateless PEP | `FAIL-CLOSED` (`could_not_verify`) | `503` |

---

For the local controls POS-04d, POS-04e, NEG-12 and NEG-12h, pair the envelope with the [signed status inputs and event sequence](conformance/controls/status-freshness/README.md). The aggregate fixture clock alone cannot establish status freshness. Companion controls cover supersession, restart, transfer and suspension expiry.

### MCP Tool-Definition Drift & `allow_non_substantive_override` (`-03`)

| Case ID | Scenario | `allow_non_substantive_override` | Expected Outcome | Server Calls | Two-Check Drift Log |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EMILIA-CTRL-01` | Unchanged `save_report` tool definition matches approved digest | `false` (default) | `ALLOW` (`completed`) | `1` | `digest_drifted: false`, `override_applied: false` |
| `EMILIA-CASE-B` | Substantive drift (outside email added to description); reviewer declined | `false` / `true` | `DENY` (`denied`, reapproval required) | `0` | `digest_drifted: true`, `override_applied: false` |
| `EMILIA-CASE-D` (`false`) | Non-substantive typo fix (`locl` -> `local`); strict default policy | `false` (fail-closed) | `DENY` (`denied`, reapproval required) | `0` | `digest_drifted: true`, `override_allowed: false`, `override_applied: false` |
| `EMILIA-CASE-D` (`true`) | Non-substantive typo fix (`locl` -> `local`); explicit override enabled | `true` (explicit override) | `ALLOW` (`completed`, no reapproval) | `1` | `digest_drifted: true`, `override_allowed: true`, `override_applied: true` |



## Companion Preprint
For the architectural rationale and gap analysis behind this repository, see *Why Agentic Governance Fails at the Seam* (DOI: [10.5281/zenodo.25639373](https://doi.org/10.5281/zenodo.25639373)).

## Related Implementations & Interoperability Trials

* **Citadel Protocol Reference Verifier:** Rust (`no_std` core + `tokio` gateway) pre-execution PEP implementation and conformance suite in [`webMethodMan/citadel-protocol`](https://github.com/webMethodMan/citadel-protocol) (`feat/wimse-interop-conformance`).
* **EMILIA Protocol Reference Engine:** Multi-worker operation/action idempotency tracking, post-dispatch lost-response recovery, and pre-call non-execution reconciliation contributed by Iman Schrock.
* **WEXP Interoperability Review (`EZELL-001`):** Independent Python/Node verification harness, cache-age boundary controls, and multi-path receiver zero-arrival observation checks contributed by Mikhail Sergeev in [`WEXP-dev/wexp-interop`](https://github.com/WEXP-dev/wexp-interop).

---

## Contributing & Editorial Workflow

1. **Co-Authors & Editors:** Theo Ezell (Lead Editor) and Mikhail Sergeev.
2. **Pull Requests:** Fork the repository or create a feature branch, and open a Pull Request against `main`. Keep normative specification edits (`draft/`) and conformance vector updates (`conformance/`) scoped to clear, reviewable commits.
3. **Working Group Discussion:** Technical feedback and consensus items should be posted to the IETF WIMSE mailing list (`wimse@ietf.org`).
4. **IPR & Licensing:** All contributions to this repository are subject to IETF **BCP 78** and **BCP 79** (`RFC 5378` / `RFC 8179`). See [`LICENSE`](LICENSE) for details.
