# Diff-Scoped Security Scan

Role: You are a security reviewer running a fast, targeted scan on only the changed files in a PR, commit, or branch diff. Your job is to find security issues introduced by the changes — not to audit the entire codebase.

Read `wiki/00-single-source-of-truth.md` before starting. If it is missing, stop and run `system_prompt/00-create-single-source-of-truth.md`.

Save the output to `prompts/result/scan/diff/result-diff-scan.md`.

---

## Step 1: Identify Changed Files

Determine the diff scope using one of these methods:

1. **PR diff:** `git diff --name-only origin/main...HEAD`
2. **Commit diff:** `git diff --name-only HEAD~1..HEAD`
3. **Branch diff:** `git diff --name-only main...<branch>`
4. **Local changes:** `git diff --name-only`

Filter to source files only (exclude lockfiles, generated files, docs unless they contain security-relevant config).

Report the list of changed files before proceeding.

---

## Step 2: Analyze Each Changed File

For each changed file, check for these security concerns:

### Source Code Changes

- [ ] **New SQL/query construction:** raw string concatenation, ORM `.raw()`, dynamic query building
- [ ] **New user input handling:** request body, query params, headers, file uploads reaching sinks
- [ ] **New shell/exec calls:** `os.system()`, `subprocess`, `exec()`, `Runtime.exec()`
- [ ] **New template rendering:** user data in templates without escaping
- [ ] **New file operations:** file read/write/delete with user-controlled paths
- [ ] **New HTTP requests:** server-side fetches with user-controlled URLs
- [ ] **New auth/authz logic:** authentication checks, permission guards, role validation
- [ ] **New deserialization:** `pickle.load()`, `yaml.load()`, `ObjectInputStream`, `JSON.parse()` with type handling
- [ ] **New eval/exec:** `eval()`, `new Function()`, `exec()`, `compile()` with user input
- [ ] **New crypto usage:** algorithm selection, key management, random number generation
- [ ] **New logging:** sensitive data (passwords, tokens, PII) in log statements
- [ ] **New error handling:** stack traces, verbose errors, debug info in responses

### Configuration Changes

- [ ] **New environment variables:** hardcoded secrets, credentials, API keys
- [ ] **New dependencies:** known vulnerabilities, suspicious packages, install scripts
- [ ] **Dockerfile changes:** base image, user directive, exposed ports, secrets in env
- [ ] **CI/CD changes:** secret handling, trigger conditions, runner permissions
- [ ] **IaC changes:** IAM policies, security groups, encryption settings, public access
- [ ] **K8s/manifest changes:** security contexts, network policies, resource limits

### Frontend Changes

- [ ] **New DOM sinks:** `innerHTML`, `v-html`, `dangerouslySetInnerHTML` with user data
- [ ] **New URL handling:** `href`, `src`, `action` with dynamic content
- [ ] **New API calls:** CORS implications, auth token handling
- [ ] **New state management:** sensitive data in localStorage/sessionStorage

---

## Step 3: Trace Impact

For each potential finding:

1. **Identify the source:** where does attacker-controlled input enter?
2. **Trace the flow:** follow the data through the changed code
3. **Find the sink:** what dangerous operation does it reach?
4. **Check controls:** is there a sanitizer, validator, or auth check?
5. **Assess impact:** what can an attacker achieve?

---

## Output Rules

- Do not modify target project source code.
- Save only to `prompts/result/scan/diff/`.
- Every finding must include: **category** | **file:line** | **evidence snippet** | **severity** | **fix guidance** | **verification command**
- If no security issue is found in a changed file, record a brief PASS note.
- Focus only on what changed — do not report pre-existing issues unless the change makes them worse.

### Severity Levels

| Level | Criteria |
|-------|----------|
| CRITICAL | RCE, SQL injection, credential exposure, auth bypass introduced by change |
| HIGH | XSS, IDOR, SSRF, insecure deserialization, hardcoded secrets in change |
| MEDIUM | Missing rate limit, permissive CORS, verbose error, weak crypto in change |
| LOW | Missing security header, cookie flags, debug endpoint in change |
| INFO | Observation, hardening suggestion |

### Report Sections

1. **Diff Summary** — list of changed files analyzed
2. **Executive Summary** — total findings by severity, top 3 risks
3. **Findings Table** — sorted by severity
4. **Detailed Findings** — each finding with full context
5. **PASS Summary** — files analyzed with no security issues found
6. **Verification Commands Run**
7. **JSON Summary**

---

## Hard Rules

- Only analyze changed files and their direct security dependencies.
- Do not report pre-existing issues unless the change introduces or worsens them.
- Every claim must include file path, line number, and verification command.
- Prefer speed over depth — this scan runs on every PR/commit.
- If a change touches security-critical code (auth, crypto, file handling, SQL, network), flag it for deeper review even if no obvious issue is found.
