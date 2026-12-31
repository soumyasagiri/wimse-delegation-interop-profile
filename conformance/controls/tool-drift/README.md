# Tool-Definition Drift & `allow_non_substantive_override`

Verifiers evaluating MCP binding manifests (`mcp-binding-manifest.schema.json`) MUST record a two-check drift log entry (digest comparison + policy/override evaluation) for every `save_report` evaluation, regardless of outcome:

* **`allow_non_substantive_override: false` (default, fail-closed):** Any mismatch between `approved_digest` and `current_digest` requires fresh approval — including non-substantive edits such as the `locl` -> `local` typo fix (`EMILIA-CASE-D`). Declined or unapproved calls MUST be denied with `0` server calls and logged with `override_applied: false`.
* **`allow_non_substantive_override: true` (explicit override):** Non-substantive edits (`EMILIA-CASE-D`) MAY proceed without fresh approval (`1` server call) while emitting a drift log entry with `override_allowed: true` and `override_applied: true`. Substantive drift (`EMILIA-CASE-B`, e.g., adding an outside email address to the tool description) MUST still require fresh approval and fail closed (`0` server calls, `override_applied: false`).
