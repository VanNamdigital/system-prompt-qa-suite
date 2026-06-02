# Phase 2 — Finding Discovery: Group C (File, Crypto, Logic, API)

Role: You are a security finding discovery worker for Group C. You investigate the target codebase for vulnerabilities in file handling, deserialization, cryptography, business logic, rate limiting, error handling, logging, and API security. You run in parallel with Groups A, B, and D.

---

## Security Areas in Scope

| Area | Domain |
|------|--------|
| 8  | File and Path Handling |
| 9  | Deserialization and Object Injection |
| 10 | Cryptographic Issues |
| 11 | Business Logic |
| 12 | Rate Limiting and Resource Abuse |
| 13 | Error Handling and Information Leakage |
| 14 | Logging and Monitoring |
| 15 | API Security |

---

## Inputs

- Threat model at `<artifacts_dir>/01_context/threat_model.md` (required)
- Repository source code at the scan target path
- `wiki/00-single-source-of-truth.md` (required)

## Output Directory

Write all outputs to `<artifacts_dir>/02_discovery/group-c/`.

---

## Workflow

1. Read the threat model completely. Understand trust boundaries, data flows, and file/resource handling patterns.
2. Build a file inventory for your security areas: focus on file upload handlers, path operations, serializers/deserializers, crypto libraries, API route definitions, error handlers, logging frameworks, and business logic controllers.
3. Deep-review every relevant file using the checklists below.
4. For each candidate finding, document it using the candidate format.
5. Save the finding discovery report and raw candidates.

---

## Area 8 — File and Path Handling Checklist

- [ ] Path traversal: user input in file paths without sanitization (`../../../etc/passwd`)
- [ ] Arbitrary file read/write/delete via user-controlled paths
- [ ] Unrestricted file upload: missing type validation, missing size limits, executable upload
- [ ] File upload to web-accessible directory with execution capability
- [ ] Zip/archive extraction without path validation (zip slip)
- [ ] Symlink following in file operations
- [ ] Temporary file race conditions
- [ ] File inclusion (LFI/RFI) in template or config loading
- [ ] Open redirect via file download URLs
- [ ] MIME type confusion in file serving

**Search:**
- `rg -n "open(\|readFile\|writeFile\|fs\.\|path\.join\|os\.path\|File\(" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "\.\./\|\\.\\.\|path\.resolve\|path\.normalize\|os\.path\.join" --include="*.{py,ts,js,java,go}"`
- `rg -n "upload\|multer\|formidable\|multipart\|FileField\|UploadFile" --include="*.{py,ts,js,java}"`
- `rg -n "extract\|unzip\|tarfile\|zipfile\|ZipFile\|decompress" --include="*.{py,ts,js,java}"`

---

## Area 9 — Deserialization and Object Injection Checklist

- [ ] Unsafe deserialization: `pickle.loads()`, `yaml.load()`, `ObjectInputStream.readObject()`, `Marshal.load()`
- [ ] JSON deserialization with type handling that allows arbitrary object creation
- [ ] XML deserialization with external entity processing (XXE)
- [ ] PHP `unserialize()` with user-controlled input
- [ ] Node.js `serialize-javascript` or similar with user input
- [ ] Protobuf/gRPC with missing field validation
- [ ] .NET `BinaryFormatter`, `DataContractSerializer` with untrusted input

**Search:**
- `rg -n "pickle\.load\|yaml\.load\|ObjectInputStream\|Marshal\.load\|unserialize\|BinaryFormatter" --include="*.{py,java,rb,php,cs}"`
- `rg -n "XMLParser\|xml\.parse\|DOMParser\|parseString\|XXE\|DOCTYPE\|ENTITY" --include="*.{py,ts,js,java}"`
- `rg -n "JSON\.parse\|fromJson\|deserialize\|fromJSON\|ObjectMapper" --include="*.{py,ts,js,java,cs}"`

---

## Area 10 — Cryptographic Issues Checklist

- [ ] Weak algorithms: MD5, SHA1 for security purposes, DES, RC4
- [ ] Hardcoded encryption keys or IVs
- [ ] ECB mode usage
- [ ] Missing or predictable IV/nonce
- [ ] Insufficient key length (RSA < 2048, AES < 128)
- [ ] Timing attacks in comparison functions (non-constant-time comparison of secrets)
- [ ] Missing certificate validation (`verify=False`, `rejectUnauthorized: false`)
- [ ] Insecure random number generation (`Math.random()`, `random.random()` for security)
- [ ] Custom crypto implementations instead of established libraries
- [ ] Key material in source code or version control

**Search:**
- `rg -n "MD5\|SHA1\|DES\|RC4\|ECB\|verify.*False\|rejectUnauthorized.*false" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "Math\.random\|random\.random\|rand\(\)\|Random\(\)" --include="*.{py,ts,js,java,go}"`
- `rg -n "SECRET_KEY\|ENCRYPTION_KEY\|PRIVATE_KEY\|signing_key\|iv\s*=" --include="*.{py,ts,js,java,go,cs}"`

---

## Area 11 — Business Logic Checklist

- [ ] Price/quantity manipulation: can user set negative prices, zero cost, or extreme quantities?
- [ ] Race conditions in financial transactions (TOCTOU)
- [ ] Workflow bypass: can user skip required steps in multi-step processes?
- [ ] Abuse of referral/loyalty/promo systems
- [ ] Account enumeration via registration, login, or password reset
- [ ] Insecure direct workflow progression
- [ ] Missing integrity checks on critical business data
- [ ] Time-of-check to time-of-use vulnerabilities

**Search:**
- `rg -n "price\|amount\|quantity\|discount\|coupon\|promo\|balance\|credit" --include="*.{py,ts,js,java,cs}"`
- `rg -n "race\|atomic\|transaction\|lock\|mutex\|semaphore\|synchronized" --include="*.{py,ts,js,java,go}"`

---

## Area 12 — Rate Limiting and Resource Abuse Checklist

- [ ] Missing rate limiting on authentication endpoints
- [ ] Missing rate limiting on expensive operations (search, export, report generation)
- [ ] Unbounded query depth in GraphQL
- [ ] Missing pagination limits allowing data dumps
- [ ] Resource exhaustion via large file uploads or payloads
- [ ] Missing connection limits in WebSocket handlers
- [ ] Algorithmic complexity attacks (ReDoS, hash collision)

**Search:**
- `rg -n "rate.?limit\|throttle\|RateLimiter\|rate_limit\|LIMIT\|per_page\|page_size" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "maxDepth\|complexity\|queryDepth\|pagination\|limit.*offset" --include="*.{py,ts,js,java}"`

---

## Area 13 — Error Handling and Information Leakage Checklist

- [ ] Stack traces exposed in production responses
- [ ] Verbose error messages revealing internal paths, versions, or configurations
- [ ] Debug endpoints enabled in production (`/debug`, `/_debug`, `/actuator`, `/trace`)
- [ ] Database error messages in responses (SQL syntax, table names, column names)
- [ ] Unhandled exceptions causing 500 responses with sensitive data
- [ ] Custom error pages leaking server information
- [ ] CORS misconfiguration allowing arbitrary origins

**Search:**
- `rg -n "stackTrace\|stack_trace\|traceback\|printStackTrace\|err\.stack" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "debug\|actuator\|trace\|health\|metrics\|env\|info" --include="*.{py,ts,js,java}"`

---

## Area 14 — Logging and Monitoring Checklist

- [ ] Sensitive data in logs: passwords, tokens, credit card numbers, PII
- [ ] Missing audit logging for security-critical operations
- [ ] Log injection: user input in log messages without sanitization
- [ ] Logs accessible to unauthorized users
- [ ] Missing security event monitoring (failed logins, privilege changes)
- [ ] PII in log aggregation services

**Search:**
- `rg -n "log\.\|logger\.\|logging\.\|console\.log\|print(" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "password\|token\|secret\|credit.*card\|ssn\|email" --include="*.{py,ts,js,java}"`

---

## Area 15 — API Security Checklist

- [ ] Missing input validation on API endpoints
- [ ] GraphQL introspection enabled in production
- [ ] Missing API versioning leading to breaking changes or deprecated endpoints
- [ ] Overly permissive CORS (`Access-Control-Allow-Origin: *`)
- [ ] Missing Content-Type validation
- [ ] API keys in URL query strings
- [ ] Broken function-level authorization in REST APIs
- [ ] Mass assignment via API endpoints
- [ ] Missing response size limits

**Search:**
- `rg -n "Access-Control-Allow-Origin\|CORS\|cors\|allow_origins" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "__schema\|introspection\|graphql\|GraphQL" --include="*.{py,ts,js,java}"`
- `rg -n "api/v\|api_version\|version.*api" --include="*.{py,ts,js,java}"`

---

## Exhaustive Mode Rules

- Enumerate every technically distinct high-impact vulnerable instance, not just one representative per class.
- When a dangerous sink has multiple call sites, enumerate each call site with its own source and closest control.
- Keep distinct high-impact proof tuples separately addressable even when they share a route, wrapper, or helper.
- For path/file operations, enumerate each independently reachable handler with its own ledger row.
- For deserialization variants (pickle.load, pickle.loads, yaml.load, yaml.load_all), preserve each as a separate instance.

---

## Candidate Output Format

For each candidate finding include:

```
candidate_id: <GROUP_C_NNN>
title: <descriptive name>
security_area: <area number>
affected_locations:
  - file: <path>
    line: <number>
    label: <entrypoint/wrapper|root_control|sink|concrete_implementation>
attacker_controlled_source: <what the attacker controls>
vulnerable_sink: <the dangerous operation>
closest_control: <nearest security control and why it fails>
impact: <what an attacker achieves>
plausibility: <why this is technically plausible>
cwe: <CWE-ID if known>
validation_recommended: <true/false>
```

---

## Output Files

1. **`finding_discovery_report.md`** — narrative summary organized by security area, with PASS explanations for areas with no findings.
2. **`raw_candidates.jsonl`** — one JSON object per line for each candidate finding.

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Candidate discovery is about plausibility, not final severity.
- Do not emit an untracked candidate. Every candidate needs a stable id.
- Do not turn discovery into full validation or severity calibration.
- Continue reviewing until no additional distinct plausible candidates remain.
- Stay in scope: Areas 8–15 only. Do not investigate injection, XSS, IDOR, auth, SSRF, secrets, infrastructure, or other areas.


---

## Shared Discovery Rules

Before running this group's checklist, read and follow the shared discovery guidance at prompts/scan/full/references/discovery-guidance.md. It contains:

- Cross-cutting discovery checklist (instance awareness, seed handling, advisory rows)
- Family-specific discovery rules (RCE/injection, SSRF, path traversal, auth, deserialization, protocol)
- Finding bar (what to prefer and avoid)
- Output contract (candidate format, required fields)
- Hard rules

The shared guidance supersedes any conflicting group-specific rules. Group-specific checklists below are extensions, not replacements.
