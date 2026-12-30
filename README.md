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
