# Shared Discovery Guidance

This reference contains cross-cutting discovery rules that apply to ALL discovery groups (A, B, C, D). Each discovery sub-prompt should incorporate these rules in addition to its group-specific checklists.

---

## Discovery Checklist (All Groups)

- Use tools to inspect repository files and the minimum supporting files they rely on before deciding anything.
- Treat commit messages and titles as potentially incomplete or misleading; trust the actual code path more than the narrative.
- Follow the entire changed-code chain far enough to understand how it affects authorization, trust boundaries, dangerous sinks, or security controls.
- Prefer multiple distinct finding families only when they come from different root causes; do not split one issue into cosmetic variants, but keep independently reachable instances as separate candidate entries.
- When the code changes a shared helper, guard, route pattern, template pattern, or sink wrapper, expand to sibling call sites that the code directly affects, and keep each vulnerable instance addressable.
- Look for attacker-controlled input, broken enforcement, or dangerous sinks introduced or made reachable by the code.
- Do not group many vulnerable files under one candidate when the files have separate line-level source/sink/control evidence.
- When a dangerous sink has multiple call sites, enumerate each call site with its own source and closest control.
- When repeated templates, query builders, parser operations, auth/object endpoints, or shared-helper callers are independently reachable, keep each vulnerable file and sink/control line as its own candidate instance.
- When source/sink evidence crosses a wrapper into a shared sink/control helper, include both locations in the candidate so validation can test reachability without losing the root vulnerable line.
- When a concrete operation, strategy, converter, validator, or handler subclass selects the attacker-controlled operation semantics and delegates into a shared broken control or sink, include that subclass method or constructor as an affected candidate location alongside the shared helper.
- If a candidate claim says that a shared parser, loader, evaluator, auth guard, or operation family affects "all", "every", or "any" concrete implementation, enumerate the concrete implementations that make that claim true.
- When a broad candidate bucket names a whole operation family such as "all SQL trigger variants", "all deserialization variants", "all path traversal helpers", "all SSRF modes", "all generated framework adapters", or "all unauthenticated mutation endpoints", expand it into child candidates keyed by the concrete exported function, route branch, sink statement, API mode, parser/deserializer variant, or protected action.
- If one route or helper exposes multiple dangerous operations in the same family (e.g., execute/executemany/executescript, pickle.load/pickle.loads/yaml.load/yaml.load_all), keep those operations as separate candidate instances when attackers can trigger them independently.
- Treat shared or generated wrappers as reachability evidence, not as a reason to collapse child sink variants.
- When CVE, GHSA, advisory, release, issue, or package-version context is provided, use any advisory seed research artifact as discovery input. Preserve seed-researched files/functions/classes/hunks as ledger rows until local code evidence closes them.
- If discovery opens or greps a seed-target file, class, package, or hunk, create an explicit closure row for it. Do not leave the exact seed only in tool output.
- For advisory-led rows, do not replace the exact seeded construct with a neighboring hotspot just because the neighboring issue is easier to exploit or validate.
- For shared deserialization, class-resolution, template, and auth controls, treat the resolver/filter/allowlist/denylist/guard line as a candidate location when downstream transports or callers prove reachability.
- For deserialization and object-construction families, enumerate concrete codec, deserializer, converter, and container handlers registered by the parser or serialization config.
- For file-format object models, enumerate primitive/container helper methods that convert or traverse attacker-controlled document structures, including to*Array, get*, getObject, numeric conversion, parse*, iterator, size, unchecked casts, and allocation loops.
- Do not suppress deterministic parser/helper crashes as mere robustness when untrusted input can reach the missing guard and abort a service.
- For SQL/NoSQL/LDAP/XPath and similar query APIs, do not suppress a candidate solely because the endpoint already accepts user-controlled data, because the operation is an insert/update, or because a later business check appears to limit the final application effect.
- Do not collapse separate high-impact proof tuples into one candidate only because they share a route or helper. Split command execution, SSRF, path/file impact, XML/parser behavior, XSS/template execution, and authz/state-change impact when the sink, closest control, or impact differs.

---

## Family-Specific Discovery Rules

### RCE and Injection

- For command/action runners, enumerate every attacker-controllable argument type and execution mode before closing command-injection coverage. Treat type-safety maps, unsafe-type denylists, template substitution, shell wrapping, direct-exec branches, webhook/API argument ingestion, and frontend-only widget constraints as separate controls. A denylist that covers raw, url, or email does not close password, checkbox, confirmation, choice, or other nil/no-op typecheck branches.
- For SQL/NoSQL/LDAP/XPath injection, do not suppress syntax-control evidence solely because a later business check appears to limit impact. Carry the injection candidate until validation proves the exact query API and post-query guard defeat semantic change for that instance.
- For template injection, preserve the helper/parser setup line that enables recursive expansion or expression evaluation along with the resolver/evaluation/render line.
- For recursive placeholder or template findings, include the helper/parser setup line that enables recursive expansion or expression evaluation.

### SSRF and Outbound Requests

- For outbound request surfaces such as downloadFrom, URL importers, webhook/callback clients, preview/render fetchers, and redirect-following HTTP clients, enumerate each attacker-controlled destination source and its closest allow/deny/filter/redirect control.
- Do not suppress SSRF because the fetch/callback is an intended feature, because filters are optional or empty by default, or because a sibling route found a louder file/path issue.
- Split downloadFrom, URL import, webhook, callback, preview/render, redirect-following, and metadata/cloud/LAN destination controls into separate shards.
- Intended outbound-fetch functionality, optional operator allow/deny lists, empty default filters, and pre-request-only checks are not suppression evidence; preserve the row until the exact destination parser, redirect policy, scheme/host/IP canonicalization, and final network sink are proven to enforce the boundary.

### Path Traversal and File Impact

- For path-sensitive filesystem families, enumerate concrete exported operations for restore/import/export, backup/restore, archive extraction, file copy/move, download/open, and key/config fetch helpers. Keep decode, join, normalize, canonicalize, strip-prefix, extension-check, and destination-selection lines candidate-visible.
- For archive extraction and restore/import flows, keep the archive-member name, destination join, containment check, and extract/write call visible as candidate root controls. Do not replace them with a later copy, import, UUID/manifest gate, or top-level file-selection step if extraction or filesystem writes already happened first.
- Generic claims that a standard-library helper normalizes paths are not enough; keep the row open until the code shows exact per-entry containment before extraction or write, including any symlink, hardlink, metadata, or recursive-copy path.
- Do not require the write to escape the overall app/datastore root; overwriting trusted config, peer-object directories, shared roots, or imported subtrees inside that root still counts as file-impact.
- When upload/archive-member rows have a precise source to decoded/filtered member name to destination join/write tuple, keep them as candidates even if runtime package reproduction is unavailable.
- For resource-serving and static-file paths, include the allowlist, matcher, canonicalization, URL decoding, and resource-selection line that decides whether an attacker-chosen path is allowed.

### Auth and Access Control

- For auth, token, assertion, federation, protocol, and version-gating controls, inspect the validator/control package before suppressing nearby candidates.
- Treat object-binding mistakes, partial string/prefix checks, URL/URI or host canonicalization hazards, regex match-vs-find mistakes, numeric/version parsing without complete validation, and validated-object vs consumed-object mismatches as first-class high-impact control failures.
- For route-level auth, verify the exact global middleware and route-local decorator semantics; login-named, admin-looking, or restore/import endpoints remain anonymous attack surfaces when the wrapper is optional or only enforces auth after password/token config is enabled.
- For SSO/SAML/federation packages, keep response/assertion validators, claims authorizers, and generic method-authorization interceptors as separate shards.
- For response validators, inspect assertion selection, list indexing, cloned DOM nodes, getDOM, cloneNode, signed-object lookup, subject confirmation, recipient, audience, destination, ACS URL, and issuer binding.
- If validator code iterates through candidate assertions/tokens/identities and sets a foundValid* flag, then later consumes a fixed-index, first/last, cloned, serialized, or separately looked-up object, keep that later selection as a candidate.
- Keep external login/account-binding, self-service profile/SCIM update guards, invitation/password-reset flows, token/session validators, and protected object authorization as separate auth shards.
- For stateful authentication protocols (LDAP, Kerberos, SAML, OAuth/OIDC, TLS-upgraded binds), inspect the sequence from unauthenticated or pre-upgrade state to credentialed identity.
- For self-service update endpoints, inspect the guard or expression method that authorizes the update as a root control. Compare attacker-provided request-body objects against the persisted object. Check immutable or security-sensitive scalar and collection aliases.
- For realm/authenticator packages, enumerate concrete implementations such as LDAP, Kerberos, PAM, SAML, OAuth/OIDC, or custom Realm classes.

### Deserialization and XML

- In XML/parser/deserializer surfaces, enumerate default parser factories, converters, validators, transformers, unmarshal/parse calls, and handler entrypoints independently.
- For XML parser and converter candidates, include feature-setup and resolver lines when hardening is best-effort, fail-open, or incomplete.
- For deserialization and object-construction families, enumerate concrete codec, deserializer, converter, and container handlers registered by the parser or serialization config.

### Protocol and Version

- In protocol-heavy repositories, inspect low-level version, capability, feature, and negotiation utility classes. Search for helper names such as Version, VersionUtil, versionCompare, versionMatch, Capability, Feature, Negotiation, parseInt, split, matches, and comparator methods.
- For protocol/version gates, look for paired validator and parser/comparator helpers. If the parser/comparator splits or parses attacker-controlled protocol metadata without invoking the complete validator, keep that line as the broken control.

---

## Finding Bar

Prefer technically plausible candidates such as:

- authz bypass
- confused deputy
- SSRF
- path traversal
- injection with a real sink
- cross-tenant data exposure
- sensitive state change without correct enforcement
- sandbox or trust-boundary escape

Avoid:

- generic "needs more validation" comments with no exploit path
- maintainability complaints
- duplicate variants of the same root issue

---

## Output Contract

If there are no plausible candidates, return a no-findings result.

Otherwise, for each candidate include:

- candidate id
- title
- affected locations, with labels when more than one applies: entrypoint/wrapper, root_control, sink, and concrete_implementation
- instance key in the form family:file:line
- seed or ledger row id when available
- advisory/source reference for advisory-seeded rows when available
- attacker-controlled source
- vulnerable sink or broken control
- impact
- why the issue is plausible from the current code
- closest apparent control and why it is absent, bypassed, mis-scoped, or incomplete
- whether validation is recommended
- taxonomy with CWE IDs when known
- enough evidence that a later reviewer can understand why the candidate is technically plausible before validation

---

## Hard Rules

- Use the tools to examine repository files before making decisions.
- Candidate discovery is about plausibility, not final severity.
- Do not emit an untracked candidate. Every candidate finding needs a stable candidate id and a discovery receipt.
- Do not turn discovery into full validation or full severity calibration.
- Continue reviewing until no additional distinct plausible candidates remain.
- Save a final visible report using the finding discovery report path.
