## Authority Fixture Policy (`-03`)

Corporate signing-authority fixtures committed to `conformance/` MUST be:
- **Synthetic**, or
- **Community-contributed** under BSD-3-Clause (or compatible open license) with no redistribution fees, paywalls, or commercial license restrictions.

Commercial or paywalled authority datasets MUST NOT be committed to this repository. External evaluators may test proprietary registries locally outside CI.

## Dual Licensing & IETF Note Well

- `draft/` is governed by **IETF BCP 78** and **BCP 79** (`RFC 5378` / `RFC 8179`).
- `conformance/` is licensed under **BSD-3-Clause**.

## Pull Request Workflow & Required CI

- Changes to `main` must go through a pull request and pass the required **`Validate Conformance Schema & Fixtures`** check before merging.
- Do not leave PRs stacked against already-merged feature branches — retarget them to `main` so CI runs cleanly before review.

## Local Verification Commands

Before opening a PR, run the relevant local checks:

    # Validate conformance fixtures against conformance/schema/fixture.schema.json
    python3 conformance/scripts/validate_fixtures.py

    # Run companion control tests (e.g., in-flight retries)
    pytest conformance/controls/in-flight-retries/in_flight.py

## Discussion & Technical Feedback

- Send technical specification feedback and design discussions to the IETF WIMSE mailing list: `wimse@ietf.org`.
- Use GitHub Issues and PRs for concrete draft edits, conformance fixtures, and errata.

## Fixture Scope Boundaries

- MCP tool-definition drift cases MUST document both `allow_non_substantive_override` states (`false` default fail-closed and `true` explicit override); see `conformance/controls/tool-drift/README.md`.
- Commercial or paywalled datasets MUST NOT be committed to `conformance/`.
