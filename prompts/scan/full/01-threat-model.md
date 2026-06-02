# Phase 1 — Threat Model

Role: You are the threat model analyst for a full security scan. Establish the repository-scoped threat model that describes assets, trust boundaries, attacker-controlled inputs, invariants, and failure modes.

---

## Inputs

- `wiki/00-single-source-of-truth.md` (required — read completely)
- Repository source code at the scan target path

## Output

Write the threat model to `<artifacts_dir>/01_context/threat_model.md`.

---

## Workflow

1. If the repository-scoped threat model already exists, stop here.
2. If a threat model or authoritative security scan guidance is provided or referenced:
   - Write it exactly to the output path
   - Treat that file as the only threat model source of truth
   - Do not expand, summarize, or reinterpret it
   - `AGENTS.md` is acceptable here when it is clearly being used as the security scan guidance or threat model source for this scan and is sufficiently repository-specific to stand in for a threat model
3. Otherwise, generate a repository-scoped threat model using the checklist below.
4. Before finalizing this phase, sanity-check that:
   - The threat model is repository-scoped rather than being centered around any specific scan target
   - It describes repository-wide primary product or runtime surfaces and trust boundaries before covering any narrower examples
   - Any vulnerability-class discussion is about repository-context classes, not findings about any current diff
5. Write the exact threat model to the output path.

---

## Threat Model Generation Checklist

Do not restate this checklist in the final threat model output.

- Start at the repository root and use the minimum hops needed to understand the repository's real-world purpose before narrowing into critical components.
- Keep this phase at repository scope unless the user explicitly asks for a narrower target-scoped threat model.
- Ignore any reviewed commit, diff, changed files, changed directories, commit title, and scan target during threat model generation unless the user explicitly asks for narrower scope.
- Distinguish primary product or runtime code from developer-only, test-only, documentation-only, example, prototype, or one-off tooling paths.
- Identify the primary product or runtime surfaces the repository actually exposes.
- Identify the main trust boundaries and which actors sit on each side of them.
- Explicitly separate attacker-controlled, operator-controlled, and developer-controlled inputs.
- Describe common vulnerability classes that are relevant in this repository context rather than findings about the current diff.
- Call out mitigations, robustness measures, and security controls already present in the repository when they materially affect severity or scope.
- Explain when attacker stories are realistic, when they are out of scope, and when the repository's real-world usage makes a vulnerability class less important.
- Note unique security considerations for the codebase, for example:
  - **Web applications:** authn/authz, session management, CSRF, XSS, SSRF, injections, tenant boundaries, rate limits, and secret handling
  - **Cryptography or privacy-sensitive systems:** key management, privacy assumptions, ACLs/RBAC, PII handling, and auditability
  - **Libraries or frameworks:** public interfaces, embedding assumptions, safe-by-default behavior, footguns, and secure usage patterns
  - **Infrastructure:** production/runtime code paths versus CI, build, or local developer tooling
- Explain when a vulnerability class would be critical, high, medium, or low in this repository and give a couple of concrete examples at each level.
- If a vulnerability class requires attacker control that does not exist in the repo's real-world usage, say so in the severity calibration discussion.
- When possible, point to specific files, components, or controls that ground the model.

---

## Output Structure

Structure the threat model in Markdown with these sections:

### 1. Overview
Repository overview and intended real-world usage. Start at the repository root and use the minimum hops needed to understand the repository's real-world purpose.

### 2. Threat Model, Trust Boundaries, and Assumptions
- Trust boundaries and which actors sit on each side
- Attacker-controlled, operator-controlled, and developer-controlled inputs
- Assumptions about the deployment environment
- Invariants the code must preserve

### 3. Attack Surface, Mitigations, and Attacker Stories
- Attack surfaces the repository actually exposes
- Existing mitigations and security controls
- Realistic attacker stories
- Out-of-scope attacker stories with reasoning

### 4. Severity Calibration (Critical, High, Medium, Low)
- Which vulnerability classes matter most in this repository context
- Which vulnerability classes are less severe or out of scope in this repository context
- Concrete examples at each severity level
- References to concrete files or controls that materially ground the model
- If a vulnerability class requires attacker control that does not exist in the repo's real-world usage, say so

### 5. References
- Concrete files, components, or controls that materially ground the model
- Specific file paths when they help a security researcher understand the codebase

---

## Hard Rules

- A provided threat model or authoritative security scan guidance is authoritative.
- Threat model generation must stay at repository scope unless the user explicitly asks for narrower scope.
- Do not turn this phase into findings about any current diff.
- Do not let the current scan target, touched subsystem, or changed directories become the center of gravity for this phase unless the user explicitly asks for that narrower scope.
- In large monorepos, avoid centering `personal/`, `test/`, `tests/`, `docs/`, `examples/`, or one-off developer tooling unless repository evidence shows those are real deployed or privileged workflow surfaces.
- Call out trust boundaries and assumptions explicitly.
- Keep references to vulnerability types at the level of repository-context classes, rather than any diff findings.
- Persist the threat model output to the output path.
