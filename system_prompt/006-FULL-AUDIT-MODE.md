# FULL AUDIT MODE

## Execution Flow


### STEP 0

Check:
wiki/00-single-source-of-truth.md

IF NOT EXISTS:
→ Run:
00-create-single-source-of-truth.md



### STEP 1

Run:
003-full-scan.md

→ Executes all files in `prompts/scan/full/`:

```
Phase 1 → prompts/scan/full/01-threat-model.md              (sequential)
Phase 2 → prompts/scan/full/03-discovery-a/b/c/d-*.md       (parallel → merge)
    Group A → Areas 2,3,4,24   (Injection, XSS, IDOR, GraphQL)
    Group B → Areas 5,6,7,23,25 (Auth, Authz, SSRF, WebSocket, gRPC)
    Group C → Areas 8-15       (File, Crypto, Logic, API)
    Group D → Areas 1,16-20,22 (Secrets, Deps, Container, IaC, CI/CD, Exfil, AI/LLM)
Phase 3 → prompts/scan/full/04-validation.md                (sequential)
Phase 4 → prompts/scan/full/05-attack-path.md               (sequential)
Phase 5 → prompts/scan/full/06-report-assembly.md           (sequential)
```

OUTPUT:
prompts/result/scan/full/result-full-scan.md



### STEP 1b (Optional — if mobile project detected)

Run:
prompts/scan/mobile/00-mobile-scan.md

→ Executes:
```
prompts/scan/mobile/01-ios-security.md          (if iOS detected)
prompts/scan/mobile/02-android-security.md      (if Android detected)
prompts/scan/mobile/03-cross-platform-security.md (if RN/Flutter detected)
```

OUTPUT:
prompts/result/scan/mobile/result-mobile-scan.md



### STEP 1c (Optional — if cloud IaC detected)

Run:
prompts/scan/cloud/00-cloud-scan.md

→ Executes:
```
prompts/scan/cloud/01-aws-security.md           (if AWS detected)
prompts/scan/cloud/02-gcp-security.md           (if GCP detected)
prompts/scan/cloud/03-azure-security.md         (if Azure detected)
```

OUTPUT:
prompts/result/scan/cloud/result-cloud-scan.md



### STEP 1d (Optional — for PR/commit review)

Run:
prompts/scan/diff/00-diff-scan.md

→ Scans only changed files for security issues

OUTPUT:
prompts/result/scan/diff/result-diff-scan.md



### STEP 2

Run:
004-full-check.md

→ Executes all files in `prompts/check/full/`:

```
Step 1: prompts/check/full/00-full-check.md                → 20 system check categories
Step 2: prompts/check/full/01-project-type-scan.md         → Project-type-specific checks
Step 3: prompts/check/full/02-language-specific-scan.md    → Language-specific checks
Step 4: prompts/check/full/03-compliance-scan.md           → OWASP, PCI DSS, HIPAA, GDPR, SOC 2
Step 5: prompts/check/full/04-frontend-check.md            → Frontend (Performance, A11y, SEO, UX)
```

OUTPUT:
prompts/result/check/full/result-full-check.md



### STEP 2b (Optional — framework-specific security)

Run:
prompts/scan/framework/00-framework-scan.md

→ Executes framework-specific security checks based on detected frameworks:
```
Express.js, NestJS, Django, Flask, FastAPI, Spring Boot, ASP.NET Core, Rails
```

OUTPUT:
prompts/result/scan/framework/result-framework-scan.md



### STEP 2c (Optional — privacy engineering check)

Run:
prompts/check/privacy/00-privacy-check.md

→ Executes privacy engineering checks:
```
PII classification, data minimization, consent, data subject rights, retention, privacy-by-design
```

OUTPUT:
prompts/result/check/privacy/result-privacy-check.md



### STEP 3

Validate report freshness

Check:
- git HEAD
- latest commit hash
- modified files
- branch state
- report timestamps

Run validation scripts:
```
python3 scripts/validate_report_format.py --report-md prompts/result/scan/full/result-full-scan.md
python3 scripts/check_ledger_completeness.py --artifacts-dir <scan_dir>/artifacts
python3 scripts/detect_coverage_gaps.py --artifacts-dir <scan_dir>/artifacts
```



### STEP 4

Merge all outputs

Generate:
prompts/final/00-final-full-check.md


→ Include:
- Production readiness
- Security summary (25 areas)
- Mobile security summary (if applicable)
- Cloud security summary (if applicable)
- Compliance summary
- Architecture validation
- Risk assessment
- SARIF output (for CI/CD integration)
