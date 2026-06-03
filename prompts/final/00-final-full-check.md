# Full Audit Report

**Project:** [name]
**Date:** [YYYY-MM-DD]
**Mode:** Full Audit
**Report Version:** v1

---

## Change Summary

> Auto-generated when running incremental updates.

**Previous Report:** N/A | **Current Scan:** [date]
**Mode:** Full Scan (first run)

### Statistics
| Metric | Previous | Current | Change |
|--------|----------|---------|--------|
| CRITICAL | 0 | 0 | — |
| HIGH | 0 | 0 | — |
| MEDIUM | 0 | 0 | — |
| LOW | 0 | 0 | — |
| INFO | 0 | 0 | — |
| **Total** | **0** | **0** | **—** |

### New Issues (Not in Previous Report)
+ None

### Resolved Issues (Fixed Since Last Report)
- None

### Trend
- Risk Level: STABLE
- Overall Health: STABLE
- Top Priority: —

---

## Production Readiness

| Criteria | Status | Notes |
|----------|--------|-------|
| Security | [PASS / WARN / FAIL] | [details] |
| Performance | [PASS / WARN / FAIL] | [details] |
| Reliability | [PASS / WARN / FAIL] | [details] |
| Compliance | [PASS / WARN / FAIL] | [details] |
| Documentation | [PASS / WARN / FAIL] | [details] |
| Testing | [PASS / WARN / FAIL] | [details] |
| **Overall** | **[READY / NOT READY]** | **[summary]** |

---

## Executive Summary

- **Overall Risk Level:** [CRITICAL / HIGH / MEDIUM / LOW]
- **Total Findings:** [count]
- **Trend:** [IMPROVING / DEGRADING / STABLE]
- **Top 5 Priorities:**
  1. [priority]
  2. [priority]
  3. [priority]
  4. [priority]
  5. [priority]

---

## Security Summary

> Source: `prompts/result/scan/full/result-full-scan.md`

### Threat Model Highlights
[Key findings from Phase 1 threat model]

### Attack Paths Identified
[From Phase 4 attack-path analysis]

### Key Security Findings (25 Security Areas)
[Summarized findings from 5-phase full security scan]

### New Security Areas (v2)
- **Area 22 — AI/LLM and Agent Security:** prompt injection, tool-use abuse, RAG poisoning
- **Area 23 — WebSocket and Real-Time Security:** missing auth, CSWSH, channel authorization
- **Area 24 — GraphQL Deep Security:** introspection, depth attacks, field-level authz bypass
- **Area 25 — gRPC and Protocol Buffer Security:** missing auth, reflection, field validation

---

## Mobile Security Summary (if applicable)

> Source: `prompts/result/scan/mobile/result-mobile-scan.md`

[Key findings from mobile security scan — iOS, Android, React Native, Flutter]

---

## Cloud Security Summary (if applicable)

> Source: `prompts/result/scan/cloud/result-cloud-scan.md`

[Key findings from cloud security scan — AWS, GCP, Azure]

---

## Diff Scan Summary (if applicable)

> Source: `prompts/result/scan/diff/result-diff-scan.md`

[Key findings from diff-scoped scan — PR/commit review]

---

## Framework-Specific Security Summary (if applicable)

> Source: `prompts/result/scan/framework/result-framework-scan.md`

[Key findings from framework-specific security scan — Express, Django, Spring Boot, ASP.NET Core, Rails]

---

## Privacy Engineering Summary (if applicable)

> Source: `prompts/result/check/privacy/result-privacy-check.md`

[Key findings from privacy engineering check — PII classification, consent, data subject rights, retention]

---

## System Check Summary

> Source: `prompts/result/check/full/result-full-check.md`

[Key findings from full system check — 20 categories]

---

## Compliance Matrix

| Standard | Status | Critical Gaps | Notes |
|----------|--------|---------------|-------|
| OWASP Top 10 | [PASS / FAIL] | [count] | [details] |
| PCI DSS | [PASS / FAIL / N/A] | [count] | [details] |
| HIPAA | [PASS / FAIL / N/A] | [count] | [details] |
| GDPR | [PASS / FAIL / N/A] | [count] | [details] |
| SOC 2 | [PASS / FAIL / N/A] | [count] | [details] |
| ISO 27001 | [PASS / FAIL / N/A] | [count] | [details] |

---

## Architecture Validation

[Architecture assessment based on scan results]

---

## Risk Assessment

### Risk Matrix
| Area | Likelihood | Impact | Risk Level |
|------|-----------|--------|------------|
| [area] | [Low/Med/High] | [Low/Med/High] | [level] |

### Top Risks
1. [Risk description + mitigation strategy]

---

## Findings by Severity

### CRITICAL
> No critical findings.

### HIGH
> No high findings.

### MEDIUM
> No medium findings.

### LOW
> No low findings.

### INFO
> No info findings.

---

## Findings by Category

### Security Scan
> Source: `prompts/result/scan/full/result-full-scan.md`

[Detailed findings from full security scan]

### System Check
> Source: `prompts/result/check/full/result-full-check.md`

[Detailed findings from full system check]

---

## Resolved Issues (Previously Found, Now Fixed)
> Populated during incremental updates.

- None

---

## Known Acceptable Debt
> Intentional technical debt with business justification.

- None documented

---

## Recommendations

### Immediate (Before Next Deploy)
- None

### Short-term (This Sprint)
- None

### Long-term (This Quarter)
- None

---

## Coverage Gaps
> Areas not checked due to access limitations or scope restrictions.

- [list coverage gaps]

---

## Scan History

| Date | Mode | Critical | High | Medium | Low | Info | Total | Risk |
|------|------|----------|------|--------|-----|------|-------|------|
| [date] | Full | 0 | 0 | 0 | 0 | 0 | 0 | [LEVEL] |

---

## JSON Summary

```json
{
  "project": "[name]",
  "date": "[YYYY-MM-DD]",
  "mode": "full-audit",
  "report_version": 2,
  "risk_level": "[LEVEL]",
  "production_ready": false,
  "security_areas": 25,
  "severity_counts": {
    "critical": 0,
    "high": 0,
    "medium": 0,
    "low": 0,
    "info": 0
  },
  "total_findings": 0,
  "trend": "STABLE",
  "scan_lanes": {
    "full_scan": true,
    "mobile_scan": false,
    "cloud_scan": false,
    "diff_scan": false
  },
  "compliance": {
    "OWASP": "N/A",
    "PCI-DSS": "N/A",
    "HIPAA": "N/A",
    "GDPR": "N/A",
    "SOC2": "N/A",
    "ISO27001": "N/A"
  }
}
```
