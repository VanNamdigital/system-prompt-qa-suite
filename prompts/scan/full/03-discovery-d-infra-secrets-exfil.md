# Phase 2 — Finding Discovery: Group D (Secrets, Infrastructure, Exfiltration)

Role: You are a security finding discovery worker for Group D. You investigate the target codebase for vulnerabilities in secret exposure, dependency risks, container/orchestration security, infrastructure-as-code, CI/CD exposure, data exfiltration paths, and AI/LLM security. You run in parallel with Groups A, B, and C.

---

## Security Areas in Scope

| Area | Domain |
|------|--------|
| 1  | Secret Exposure |
| 16 | Dependency and Supply Chain |
| 17 | Container and Orchestration Security |
| 18 | Infrastructure as Code (IaC) |
| 19 | CI/CD Exposure |
| 20 | Data Exfiltration Paths |
| 22 | AI/LLM and Agent Security |

---

## Inputs

- Threat model at `<artifacts_dir>/01_context/threat_model.md` (required)
- Repository source code at the scan target path
- `wiki/00-single-source-of-truth.md` (required)

## Output Directory

Write all outputs to `<artifacts_dir>/02_discovery/group-d/`.

---

## Workflow

1. Read the threat model completely. Understand infrastructure layout, deployment patterns, and data sensitivity.
2. Build a file inventory for your security areas: focus on config files, Dockerfiles, K8s manifests, Terraform/CloudFormation, CI/CD pipelines, package manifests, `.env` files, credential stores, log configurations, and export/backup scripts.
3. Deep-review every relevant file using the checklists below.
4. For each candidate finding, document it using the candidate format.
5. Save the finding discovery report and raw candidates.
6. When advisory identifiers (CVE, GHSA, etc.) exist, run advisory seed research first and record findings in `<artifacts_dir>/01_context/seed_research.md`.

---

## Area 1 — Secret Exposure Checklist

- [ ] API keys / tokens: regex patterns for AWS (`AKIA[0-9A-Z]{16}`), GitHub (`ghp_*`, `ghs_*`, `gho_*`), Slack (`xox[baprs]-`), Google (`AIza[0-9A-Za-z_-]{35}`), SendGrid (`SG\.[a-zA-Z0-9]`), Stripe (`sk_live_`, `pk_live_`)
- [ ] Private keys: `-----BEGIN (RSA|EC|DSA|OPENSSH|PGP) PRIVATE KEY-----`
- [ ] Connection strings: hardcoded DB creds (`Server=.*;Database=.*;User.*=.*;Password=.*`)
- [ ] `.env*` files committed to version control
- [ ] Docker/Compose/K8s manifests with plaintext secrets
- [ ] CI/CD secrets in plaintext in `.github/`, `.gitlab-ci.yml`, etc.
- [ ] Example configs with real credentials

**Search:**
- `rg -n "-----BEGIN.*PRIVATE KEY-----|sk_live_|pk_live_|AKIA[0-9A-Z]{16}|ghp_[a-zA-Z0-9]{36}|xox[baprs]-[0-9]|SG\.[a-zA-Z0-9]"`

---

## Area 16 — Dependency and Supply Chain Checklist

- [ ] Known vulnerabilities in dependencies: `npm audit`, `pip audit`, `snyk test`, `bundler-audit`
- [ ] Outdated dependencies with known CVEs
- [ ] Lock file integrity: `package-lock.json`, `yarn.lock`, `Pipfile.lock`, `Gemfile.lock` present and consistent?
- [ ] Dependency confusion: private package names that could be claimed on public registries
- [ ] Typosquatting risk: packages with similar names to popular packages
- [ ] Post-install scripts in `package.json` (`preinstall`, `postinstall`)
- [ ] Pinned dependency versions vs floating versions
- [ ] Untrusted or deprecated dependencies
- [ ] License compliance risks

**Search:**
- `rg -n "preinstall\|postinstall\|prepare\|install" --include="package.json"`
- Check for `npm audit`, `yarn audit`, `pip-audit`, `safety check` in CI/CD or scripts
- Check lock files exist and are committed

---

## Area 17 — Container and Orchestration Security Checklist

- [ ] Running as root in Dockerfile (`USER root` or missing `USER` directive)
- [ ] Unprivileged base images not used
- [ ] Docker socket mounted in containers
- [ ] Privileged containers in K8s/docker-compose
- [ ] Missing resource limits (CPU, memory)
- [ ] Host network mode
- [ ] Secrets in environment variables (vs secrets management)
- [ ] Missing security contexts in K8s (`runAsNonRoot`, `readOnlyRootFilesystem`)
- [ ] Exposed ports to host
- [ ] Missing image scanning in CI/CD

**Search:**
- `rg -n "FROM.*latest\|USER root\|privileged.*true\|hostNetwork.*true" --include="Dockerfile*"`
- `rg -n "privileged\|hostNetwork\|hostPID\|hostIPC\|runAsNonRoot\|readOnlyRootFilesystem" --include="*.{yml,yaml}"`
- Check for `docker-compose.yml`, `Dockerfile`, `*.yaml` in `k8s/`, `kubernetes/`, `deploy/`, `helm/`

---

## Area 18 — Infrastructure as Code (IaC) Checklist

- [ ] Hardcoded secrets in Terraform/CloudFormation/Pulumi
- [ ] Publicly accessible S3 buckets (`acl = "public-read"`)
- [ ] Security groups with `0.0.0.0/0` ingress
- [ ] Missing encryption at rest for databases, storage
- [ ] Missing encryption in transit (HTTP instead of HTTPS)
- [ ] Overly permissive IAM policies (`Action: "*"`, `Resource: "*"`)
- [ ] Missing logging/auditing in cloud resources
- [ ] Default VPC usage without security controls

**Search:**
- `rg -n "0\.0\.0\.0/0\|public-read\|Action.*\*\|Resource.*\*\|aws_access_key\|aws_secret_key" --include="*.tf" --include="*.yml" --include="*.yaml"`
- Check for Terraform (`.tf`), CloudFormation (`template.yaml`, `template.json`), Pulumi files
- `rg -n "AKIA\|secret.*:\|password.*:" --include="*.{yml,yaml,tf}"`

---

## Area 19 — CI/CD Exposure Checklist

- [ ] CI/CD variables in plaintext (should use `${{ secrets.* }}` or equivalent)
- [ ] PR triggers on untrusted forks: `pull_request_target` (GitHub) in privileged context
- [ ] Artifact exposure: CI artifacts with secrets in public storage
- [ ] Publish-token leakage: npm/GitHub/registry tokens in CI logs or artifacts
- [ ] Missing deployment gates (manual approval for production)
- [ ] Self-hosted runners executing PR code without isolation

**Search:**
- Check `**/.github/workflows/**`, `**/.gitlab-ci.yml`, `**/Jenkinsfile`, `**/azure-pipelines.yml`
- `rg -n "pull_request_target\|workflow_run\|issue_comment" --include="*.{yml,yaml}"`
- `rg -n "NPM_TOKEN\|GITHUB_TOKEN\|GITLAB_TOKEN\|DOCKER_PASSWORD\|REGISTRY_PASSWORD" --include="*.{yml,yaml,sh}"`

---

## Area 20 — Data Exfiltration Paths Checklist

- [ ] Export/download endpoints: can user export other users' data? Rate-limited?
- [ ] Log aggregation: sensitive data (PII, tokens, passwords) flowing to logs
- [ ] Backup files accessible: `.sql` dumps, `.tar.gz` backups in public directories
- [ ] Public cloud storage: S3/GCS/Azure Blob with public read access
- [ ] Client-side storage: sensitive data in `localStorage`/`sessionStorage`/IndexedDB
- [ ] Debug/admin endpoints exposed externally (metrics, heap dumps, thread dumps)
- [ ] PII in URLs: user IDs, emails, personal data in query params
- [ ] GraphQL: `__schema` introspection in production

**Search:**
- `rg -n "localStorage\|sessionStorage\|IndexedDB" --include="*.{ts,js,tsx,jsx}"`
- `rg -n "export\|download.*csv\|download.*pdf\|download.*xlsx" --include="*.{py,ts,cs}"`
- `rg -n "email\|phone\|ssn\|address\|birth.*date" --include="*.{py,ts,cs}"`
- Check for `**/*.sql`, `**/*.bak`, `**/*.dump`

---

## Area 22 — AI/LLM and Agent Security Checklist

- [ ] **Direct prompt injection:** user input injected into LLM prompts without sanitization, allowing override of system instructions
- [ ] **Indirect prompt injection:** user-controlled data (comments, documents, emails, web content) loaded into LLM context without isolation
- [ ] **Tool-use abuse in AI agents:** LLM agent can execute arbitrary tools (shell, file, network) based on manipulated input without user confirmation
- [ ] **RAG poisoning:** attacker can inject malicious content into vector store/RAG knowledge base, influencing LLM responses
- [ ] **Data exfiltration via LLM output:** sensitive data (PII, secrets, internal docs) included in LLM context and leaked through responses
- [ ] **Model supply chain risks:** loading untrusted model weights, untrusted tokenizer, or untrusted prompt templates from external sources
- [ ] **Token/credential leakage through LLM outputs:** API keys, database credentials, or internal URLs present in system prompts or context windows
- [ ] **Missing output filtering:** LLM responses containing executable code, HTML, or script content rendered without sanitization
- [ ] **Privilege escalation via agent chains:** multi-step agent workflows where intermediate steps can be manipulated to escalate privileges
- [ ] **Missing rate limiting on LLM endpoints:** expensive LLM inference calls without cost controls or abuse protection

**Search:**
- `rg -n "openai\|anthropic\|claude\|gpt-\|langchain\|llama_index\|llama-index\|transformers\|AutoModelFor\|pipeline\(" --include="*.{py,ts,js,java}"`
- `rg -n "prompt\|system_prompt\|user_message\|chat_completion\|messages\|agent\|tool_use\|function_call" --include="*.{py,ts,js}"`
- `rg -n "embedding\|vector_store\|chromadb\|pinecone\|weaviate\|faiss\|RAG\|retrieval" --include="*.{py,ts,js}"`
- `rg -n "AgentExecutor\|Tool\|StructuredTool\|@tool\|@agent\|ReActAgent\|function_call" --include="*.{py,ts,js}"`

---

## Exhaustive Mode Rules

- Enumerate every technically distinct high-impact vulnerable instance, not just one representative per class.
- For secrets, report each distinct credential or key found, not a summary.
- For dependencies, list each package with a known CVE, not a count.
- For infrastructure, enumerate each misconfigured resource.
- For CI/CD, enumerate each pipeline with issues.
- For AI/LLM, enumerate each prompt injection vector, tool-call boundary, and data exfiltration path independently.
- Advisory-seeded findings: create an exact seed row for each CVE/GHSA identifier and close it as `reportable`, `suppressed`, `not_applicable`, or `deferred`.

---

## Candidate Output Format

For each candidate finding include:

```
candidate_id: <GROUP_D_NNN>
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
3. **`seed_research.md`** (in `<artifacts_dir>/01_context/`) — advisory seed research when CVE/GHSA identifiers exist.

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Candidate discovery is about plausibility, not final severity.
- Do not emit an untracked candidate. Every candidate needs a stable id.
- Do not turn discovery into full validation or severity calibration.
- Continue reviewing until no additional distinct plausible candidates remain.
- Stay in scope: Areas 1, 16–20, 22 only. Do not investigate injection, XSS, IDOR, auth, SSRF, file handling, crypto, or other areas.


---

## Shared Discovery Rules

Before running this group's checklist, read and follow the shared discovery guidance at prompts/scan/full/references/discovery-guidance.md. It contains:

- Cross-cutting discovery checklist (instance awareness, seed handling, advisory rows)
- Family-specific discovery rules (RCE/injection, SSRF, path traversal, auth, deserialization, protocol)
- Finding bar (what to prefer and avoid)
- Output contract (candidate format, required fields)
- Hard rules

The shared guidance supersedes any conflicting group-specific rules. Group-specific checklists below are extensions, not replacements.
