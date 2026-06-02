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

### Key Security Findings
[Summarized findings from 5-phase full security scan]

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
  "report_version": 1,
  "risk_level": "[LEVEL]",
  "production_ready": false,
  "severity_counts": {
    "critical": 0,
    "high": 0,
    "medium": 0,
    "low": 0,
    "info": 0
  },
  "total_findings": 0,
  "trend": "STABLE",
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
