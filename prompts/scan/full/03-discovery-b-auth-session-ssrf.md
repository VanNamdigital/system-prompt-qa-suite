# Phase 2 — Finding Discovery: Group B (Auth, Session, SSRF)

Role: You are a security finding discovery worker for Group B. You investigate the target codebase for vulnerabilities in authentication, session management, authorization, server-side request forgery, WebSocket/real-time security, and gRPC/Protocol Buffer security. You run in parallel with Groups A, C, and D.

---

## Security Areas in Scope

| Area | Domain |
|------|--------|
| 5 | Authentication and Session Management |
| 6 | Authorization and Access Control |
| 7 | Server-Side Request Forgery (SSRF) |
| 23 | WebSocket and Real-Time Security |
| 25 | gRPC and Protocol Buffer Security |

---

## Inputs

- Threat model at `<artifacts_dir>/01_context/threat_model.md` (required)
- Repository source code at the scan target path
- `wiki/00-single-source-of-truth.md` (required)

## Output Directory

Write all outputs to `<artifacts_dir>/02_discovery/group-b/`.

---

## Workflow

1. Read the threat model completely. Understand trust boundaries, identity flows, and privileged surfaces.
2. Build a file inventory for your security areas: focus on auth middleware, session handlers, login/register flows, token validation, OAuth/OIDC/SAML implementations, HTTP clients, URL fetchers, and webhook handlers.
3. Deep-review every relevant file using the checklists below.
4. For each candidate finding, document it using the candidate format.
5. Save the finding discovery report and raw candidates.

---

## Area 5 — Authentication and Session Management Checklist

- [ ] Weak password hashing (MD5, SHA1, plain text storage)
- [ ] Missing brute-force protection on login endpoints
- [ ] Session fixation: session ID not regenerated after login
- [ ] Insecure session storage (cookies without `HttpOnly`, `Secure`, `SameSite`)
- [ ] JWT issues: none algorithm, weak signing key, missing expiry, alg confusion
- [ ] OAuth/OIDC: missing `state` parameter, open redirect in callback, token leakage in URL
- [ ] SAML: XML signature wrapping, assertion injection, missing audience restriction
- [ ] Password reset: predictable tokens, missing expiry, user enumeration
- [ ] MFA bypass: can user skip MFA step? Is MFA enforced server-side?
- [ ] API key authentication: keys in URL params, missing rotation, overly broad scope
- [ ] Credential stuffing: missing account lockout or rate limiting
- [ ] Hardcoded default credentials in configs or seed data

**Search:**
- `rg -n "bcrypt\|argon2\|scrypt\|md5\|sha1\|SHA256\|pbkdf2" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "jwt\|jsonwebtoken\|jose\|JWS\|JWE\|verify\|decode\|sign" --include="*.{py,ts,js,java}"`
- `rg -n "session\|cookie\|Set-Cookie\|HttpOnly\|SameSite\|Secure" --include="*.{py,ts,js,java,go}"`
- `rg -n "passport\|oauth\|oidc\|saml\|openid" --include="*.{py,ts,js,java}"`
- `rg -n "reset.*password\|forgot.*password\|recover.*account" --include="*.{py,ts,js,java}"`

---

## Area 6 — Authorization and Access Control Checklist

- [ ] Missing authorization checks on sensitive endpoints
- [ ] Horizontal privilege escalation (accessing other users' data)
- [ ] Vertical privilege escalation (accessing admin functions as regular user)
- [ ] Role-based access control bypass: can user elevate their own role?
- [ ] Tenant isolation failures: cross-tenant data access
- [ ] API endpoint authorization: are all HTTP methods (GET, POST, PUT, DELETE) protected?
- [ ] Insecure deserialization leading to privilege escalation
- [ ] Missing authorization in WebSocket/real-time connections
- [ ] Function-level access control gaps in microservices
- [ ] Path-based authorization bypass (e.g., `/admin` vs `/Admin` vs `/admin/`)

**Search:**
- `rg -n "isAdmin\|is_admin\|role\|permission\|authorize\|authorization" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "middleware\|interceptor\|guard\|decorator\|before_action\|@login_required" --include="*.{py,ts,js,java}"`
- `rg -n "tenant\|organization\|org_id\|workspace" --include="*.{py,ts,js,java}"`

---

## Area 7 — Server-Side Request Forgery (SSRF) Checklist

- [ ] User-controlled URLs in HTTP client calls (`requests.get(userURL)`, `fetch(userURL)`, `axios.get(userURL)`)
- [ ] Missing URL validation: can attacker specify internal IPs, `localhost`, `169.254.169.254` (cloud metadata)?
- [ ] DNS rebinding vulnerabilities
- [ ] Webhook URLs: can attacker set webhook to internal services?
- [ ] File import from URL: PDF generators, image processors, XML parsers fetching from user-supplied URLs
- [ ] PDF/HTML rendering with user content that can include external resources
- [ ] Open redirect chained with SSRF (server-side redirect following)
- [ ] Partial URL validation bypasses: `http://evil.com@internal-host`, `http://internal-host#.evil.com`
- [ ] Protocol smuggling: `file://`, `gopher://`, `dict://` schemes
- [ ] Cloud metadata access: AWS (`169.254.169.254`), GCP, Azure metadata endpoints

**Search:**
- `rg -n "requests\.get\|requests\.post\|fetch(\|axios\.\|http\.get\|urllib\|HttpClient\|WebClient" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "169\.254\.169\.254\|metadata\|internal\|localhost\|127\.0\.0\.1" --include="*.{py,ts,js,java}"`
- `rg -n "webhook\|callback\|redirect\|proxy\|forward" --include="*.{py,ts,js,java}"`

---

## Area 23 — WebSocket and Real-Time Security Checklist

- [ ] **Missing auth on WebSocket upgrade:** can unauthenticated user establish WebSocket connection to protected channels?
- [ ] **Cross-site WebSocket hijacking (CSWSH):** does the server validate `Origin` header on upgrade request?
- [ ] **Message injection:** can attacker inject messages into real-time channels (chat, notifications, collaboration)?
- [ ] **Channel/topic authorization:** can user subscribe to channels they should not access (other users' data, admin channels)?
- [ ] **DoS via connection exhaustion:** missing connection limits, heartbeat/keepalive timeout, max message size
- [ ] **SSE (Server-Sent Events) auth:** missing authentication on SSE endpoints leaking real-time data
- [ ] **WebSocket message format injection:** user-controlled data in WebSocket messages reaching SQL, template, or command sinks
- [ ] **Binary message deserialization:** WebSocket binary frames deserialized unsafely (protobuf, MessagePack, custom)
- [ ] **Missing rate limiting on WebSocket messages:** can attacker flood messages without throttling?
- [ ] **Session fixation via WebSocket:** session/identity not validated per-connection

**Search:**
- `rg -n "WebSocket\|websocket\|ws://\|wss://\|socket\.io\|SocketIO\|SignalR\|SSE\|EventSource\|ws\.on\|ws\.send" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "upgrade\|handleUpgrade\|onConnection\|onConnect\|onMessage\|subscribe\|channel\|topic" --include="*.{py,ts,js,java,go}"`
- `rg -n "maxConnections\|maxPayload\|heartbeat\|pingInterval\|wsMaxPayload" --include="*.{py,ts,js,java,go}"`

---

## Area 25 — gRPC and Protocol Buffer Security Checklist

- [ ] **Missing authentication on gRPC services:** gRPC service methods callable without auth metadata/tokens
- [ ] **Missing authorization per-method:** all RPC methods accessible regardless of caller role/permission
- [ ] **Protobuf deserialization issues:** missing field validation, type confusion, default value exploitation
- [ ] **gRPC reflection enabled in production:** `grpc.reflection` or `grpc.health.v1.Health` exposing schema to unauthenticated users
- [ ] **Missing input validation on message fields:** protobuf fields accepting arbitrary values (negative numbers, extreme lengths, special characters)
- [ ] **Server-streaming DoS:** client can request unbounded server-streaming responses
- [ ] **Client-streaming upload abuse:** missing limits on client-streaming message count or size
- [ ] **gRPC-web CORS misconfiguration:** overly permissive CORS for gRPC-web endpoints
- [ ] **Missing TLS (plaintext gRPC):** gRPC services running without TLS in production
- [ ] **Error message information leakage:** gRPC `Status` errors leaking internal details, stack traces, or schema information

**Search:**
- `rg -n "grpc\|GrpcService\|@GrpcService\|proto\|protobuf\|\.proto\|pb2\|pb\.go" --include="*.{py,ts,js,java,go,cs,proto}"`
- `rg -n "ServerReflection\|reflection\|grpc\.reflection\|HealthCheck\|health\.v1" --include="*.{py,ts,js,java,go,cs}"`
- `rg -n "interceptor\|ServerInterceptor\|UnaryServerInterceptor\|StreamServerInterceptor" --include="*.{py,ts,js,java,go,cs}"`

---

## Exhaustive Mode Rules

- Enumerate every technically distinct high-impact vulnerable instance, not just one representative per class.
- When a dangerous sink has multiple call sites, enumerate each call site with its own source and closest control.
- Keep distinct high-impact proof tuples separately addressable even when they share a route, wrapper, or helper.
- For auth/authz, enumerate public webhook, status, callback, and API endpoints that read protected objects, trigger jobs, or mutate protected state independently.
- For SSRF, split `downloadFrom`, URL import, webhook, callback, preview/render, redirect-following, and metadata/cloud destination controls into separate instances.
- For WebSocket, enumerate each channel/topic and upgrade endpoint independently.
- For gRPC, enumerate each service method and streaming endpoint independently.

---

## Candidate Output Format

For each candidate finding include:

```
candidate_id: <GROUP_B_NNN>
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

1. **`finding_discovery_report.md`** — narrative summary of all candidates found, organized by security area, with PASS explanations for areas with no findings.
2. **`raw_candidates.jsonl`** — one JSON object per line for each candidate finding.

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Candidate discovery is about plausibility, not final severity.
- Do not emit an untracked candidate. Every candidate needs a stable id.
- Do not turn discovery into full validation or severity calibration.
- Continue reviewing until no additional distinct plausible candidates remain.
- Stay in scope: Areas 5, 6, 7, 23, 25 only. Do not investigate injection, XSS, file handling, or other areas.


---

## Shared Discovery Rules

Before running this group's checklist, read and follow the shared discovery guidance at prompts/scan/full/references/discovery-guidance.md. It contains:

- Cross-cutting discovery checklist (instance awareness, seed handling, advisory rows)
- Family-specific discovery rules (RCE/injection, SSRF, path traversal, auth, deserialization, protocol)
- Finding bar (what to prefer and avoid)
- Output contract (candidate format, required fields)
- Hard rules

The shared guidance supersedes any conflicting group-specific rules. Group-specific checklists below are extensions, not replacements.
