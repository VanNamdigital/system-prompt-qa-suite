# System Prompt QA Suite

A comprehensive, structured prompt system for automated security scanning, quality checking, and production-readiness review on any software project.

## Features

- **Two Audit Modes**: Quick Audit (fast) and Full Audit (comprehensive)
- **Standardized Flow**: scan → check → report
- **Incremental Updates**: Smart diff-based reporting that tracks changes over time
- **Multi-Lane Coverage**: Security, quality, compliance, frontend, language-specific, project-type-specific
- **Severity Tracking**: Unified CRITICAL/HIGH/MEDIUM/LOW/INFO system
- **History Preservation**: Never lose previous scan results

## Directory Structure

```
system-prompt-qa-suite/
├── system_prompt/                                 # Orchestrator prompts (run in order)
│   ├── 00-create-single-source-of-truth.md        # Generate project context
│   ├── 001-small-scan.md                          # Quick security scan orchestrator
│   ├── 002-small-check.md                         # Quick system check orchestrator
│   ├── 003-full-scan.md                           # Full security scan orchestrator
│   ├── 004-full-check.md                          # Full system check orchestrator
│   ├── 005-QUICK-AUDIT-MODE.md                    # Quick audit execution flow
│   └── 006-FULL-AUDIT-MODE.md                     # Full audit execution flow
│
├── prompts/
│   ├── scan/
│   │   ├── full/                                  # Full Scan Architecture
│   │   │   ├── 00-full-scan.md                    # Orchestrator entry point
│   │   │   ├── 01-threat-model.md                 # Phase 1
│   │   │   ├── 03-discovery-a-*.md                # Phase 2A: Injection, XSS, IDOR (parallel)
│   │   │   ├── 03-discovery-b-*.md                # Phase 2B: Auth, Session, SSRF (parallel)
│   │   │   ├── 03-discovery-c-*.md                # Phase 2C: File, Crypto, Logic, API (parallel)
│   │   │   ├── 03-discovery-d-*.md                # Phase 2D: Secrets, Infra, Exfil (parallel)
│   │   │   ├── 04-validation.md                   # Phase 3
│   │   │   ├── 05-attack-path.md                  # Phase 4
│   │   │   ├── 06-report-assembly.md              # Phase 5
│   │   │   └── references/
│   │   │       └── discovery-guidance.md          # Shared discovery rules
│   │   ├── small/
│   │   │   └── 00-small-scan.md                   # Quick scan categories
│   │
│   ├── check/
│   │   ├── full/
│   │   │   ├── 00-full-check.md                   # 20 system check categories
│   │   │   ├── 01-project-type-scan.md            # Project-type-specific checks
│   │   │   ├── 02-language-specific-scan.md       # Language-specific checks
│   │   │   ├── 03-compliance-scan.md              # OWASP, PCI, HIPAA, GDPR, SOC2
│   │   │   └── 04-frontend-check.md               # Frontend (Performance, A11y, SEO, UX)
│   │   ├── small/
│   │   │   └── 00-small-check.md                  # 12 quick check categories
│   │
│   ├── result/                                    # Scan/check outputs
│   ├── report/                                    # Reports
│   └── final/
│       ├── 00-final-small-check.md                # Quick Audit final report
│       └── 00-final-full-check.md                 # Full Audit final report
│
└── wiki/
    └── 00-single-source-of-truth.md               # Generated project context
```

---

## Prompt Roles

### System Prompts (Orchestrators — `system_prompt/`)

| File | Role | Output |
|------|------|--------|
| `00-create-single-source-of-truth.md` | Generate project context | `wiki/00-single-source-of-truth.md` |
| `001-small-scan.md` | Quick security scan (12 categories) | `prompts/result/scan/small/` |
| `002-small-check.md` | Quick system check (12 categories) | `prompts/result/check/small/` |
| `003-full-scan.md` | Full security scan (5 phases, 21 areas) | `prompts/result/scan/full/` |
| `004-full-check.md` | Full system check (20 + extended) | `prompts/result/check/full/` |
| `005-QUICK-AUDIT-MODE.md` | Quick audit flow | `prompts/final/00-final-small-check.md` |
| `006-FULL-AUDIT-MODE.md` | Full audit flow | `prompts/final/00-final-full-check.md` |

### Full Check Prompts (`prompts/check/full/` — executed by `004-full-check.md`)

| File | Role |
|------|------|
| `00-full-check.md` | 20 system check categories |
| `01-project-type-scan.md` | Project-type-specific checks |
| `02-language-specific-scan.md` | Language-specific checks |
| `03-compliance-scan.md` | OWASP, PCI DSS, HIPAA, GDPR, SOC 2 |
| `04-frontend-check.md` | Frontend (Performance, A11y, SEO, UX) |

### Full Scan Prompts (`prompts/scan/full/` — executed by `003-full-scan.md`)

| File | Role |
|------|------|
| `00-full-scan.md` | 5-phase entry point |
| `01-threat-model.md` | Phase 1: Threat Model |
| `03-discovery-a/b/c/d-*.md` | Phase 2: Finding Discovery (parallel) |
| `04-validation.md` | Phase 3: Validation |
| `05-attack-path.md` | Phase 4: Attack-Path Analysis |
| `06-report-assembly.md` | Phase 5: Report Assembly |

---

## Execution Flow

### QUICK AUDIT MODE

Run `system_prompt/005-QUICK-AUDIT-MODE.md`:

```
Step 0: 00-create-single-source-of-truth.md  → Generate context
Step 1: 001-small-scan.md                     → Quick security scan
Step 2: 002-small-check.md                    → Quick system check
Step 3: Merge → 00-final-small-check.md       → Final report
```

### FULL AUDIT MODE

Run `system_prompt/006-FULL-AUDIT-MODE.md`:

```
STEP 0: 00-create-single-source-of-truth.md  → Generate context

STEP 1: 003-full-scan.md                      → Full security scan
  Phase 1: 01-threat-model.md                 (sequential)
  Phase 2: 03-discovery-a/b/c/d-*.md          (parallel → merge)
  Phase 3: 04-validation.md                   (sequential)
  Phase 4: 05-attack-path.md                  (sequential)
  Phase 5: 06-report-assembly.md              (sequential)
  → result/result-full-scan.md

STEP 2: 004-full-check.md                     → Full system check
  00-full-check.md                            → 20 system check categories
  01-project-type-scan.md                     → Project-type scan
  02-language-specific-scan.md                → Language-specific scan
  03-compliance-scan.md                       → Compliance scan
  04-frontend-check.md                        → Frontend check
  → result/result-full-check.md

STEP 3: Validate report freshness              → Check git state

STEP 4: Merge → 00-final-full-check.md        → Final report
```

---

## Global Rules

### Rule 1 — Single Source of Truth (MANDATORY)

Before running ANY prompt, check if `wiki/00-single-source-of-truth.md` exists:

- **If NOT exists** → Create it first using `00-create-single-source-of-truth.md`
- **If exists** → Reuse existing context

### Rule 2 — Report Freshness

Before generating ANY report/check/result file:

If report already exists:
- Check: file creation date, last modified date, latest git commit, branch status, changed files, current HEAD version
- Verify whether report is still up-to-date
- If outdated → Re-run FULL scan/check flow
- Always prioritize latest source code state

---

## Incremental Update Logic

All prompts support incremental updates:

```
1. Check if previous report exists?
   ├── YES → Read old report → Store PREVIOUS_CONTEXT → Mode: INCREMENTAL
   └── NO  → Mode: FULL SCAN

2. Run current scan/check → CURRENT_RESULTS

3. Compare findings:
   ├── New finding → Mark [+]
   ├── Missing finding → Mark [-] (Resolved)
   ├── Changed severity → Mark [~]
   └── Unchanged → Keep as-is

4. Generate Change Summary + Scan History

5. Save updated report
```

---

## Severity System (Unified)

| Level | Scan | Check | Final (Production) |
|-------|------|-------|-------------------|
| CRITICAL | RCE, credential exposure, SQL injection | Data loss, broken SLA | CLASS A - BLOCKER |
| HIGH | XSS, IDOR, SSRF, hardcoded secrets | Breaks core workflow | CLASS A - BLOCKER |
| MEDIUM | Missing rate limit, weak crypto | Degrades experience | CLASS B - IMPORTANT |
| LOW | Missing cookie flags, debug endpoint | Cosmetic, docs-only | CLASS C - NICE TO HAVE |
| INFO | Observation, hardening suggestion | Non-blocking improvement | CLASS C - NICE TO HAVE |

---

## Scan vs Check

| | SCAN | CHECK |
|---|------|-------|
| **Goal** | Security | Quality |
| **Focus** | Vulnerabilities, exploits, attacks | Logic, performance, UX, maintainability |
| **Output** | Attack scenarios, exploit paths | Impact analysis, remediation |
| **Examples** | SQL injection, XSS, hardcoded secrets | N+1 query, missing pagination, poor UX |

---

## How to Use

### Quick Start
1. Copy this suite into your target project
2. Run the appropriate audit mode with your AI assistant:
   - **Quick Audit**: Run `system_prompt/005-QUICK-AUDIT-MODE.md`
   - **Full Audit**: Run `system_prompt/006-FULL-AUDIT-MODE.md`
3. Review the generated report in `prompts/final/`

### Incremental Scans
Run the same audit mode again after making changes. The system will automatically detect and report:
- New issues found
- Issues resolved
- Severity changes
- Trend analysis

---

## License

See [LICENSE](LICENSE) for details.
