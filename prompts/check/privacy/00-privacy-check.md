# Privacy Engineering Check

Role: You are a privacy engineering reviewer. Investigate the target codebase for privacy-related issues including PII handling, data minimization, consent management, data retention, and privacy-by-design patterns.

Read `wiki/00-single-source-of-truth.md` before starting. If it is missing, stop and run `system_prompt/00-create-single-source-of-truth.md`.

Save the output to `prompts/result/check/privacy/result-privacy-check.md`.

---

## Privacy Engineering Checklist

### 1. PII Identification and Classification

- [ ] **PII field discovery:** `grep -rn "email\|phone\|ssn\|social_security\|date_of_birth\|dob\|address\|first_name\|last_name\|full_name\|gender\|nationality\|passport\|driver_license\|credit_card\|card_number\|bank_account\|tax_id\|medical\|health\|biometric\|race\|ethnicity\|religion\|sexual_orientation\|political\|trade_union" --include="*.{py,ts,js,java,go,cs,rb}"`
- [ ] **Sensitive data in schemas:** check database schemas, migrations, ORM models for PII fields — verify each has a classification tag or documentation
- [ ] **PII in API responses:** check API endpoints for returning PII fields that callers may not need — verify field-level access control
- [ ] **PII in logs:** `grep -rn "log\|logger\|logging\|console\.log\|print(" --include="*.{py,ts,js,java,go,cs,rb}"` near PII variable names — HIGH if PII logged
- [ ] **PII in URLs:** check for PII in query parameters, path segments, or fragment identifiers — HIGH: URLs are logged by proxies, CDNs, browsers
- [ ] **PII in error messages:** check exception handlers and error responses for PII leakage

### 2. Data Minimization

- [ ] **Collection minimization:** review forms, API endpoints, and data models — are all collected fields necessary for the stated purpose?
- [ ] **Response minimization:** check API responses for returning more data than needed (e.g., returning full user object when only name is needed)
- [ ] **Storage minimization:** check if PII is stored longer than necessary for the immediate operation
- [ ] **Third-party data sharing:** `grep -rn "analytics\|tracking\|pixel\|beacon\|segment\|mixpanel\|amplitude\|facebook\|google.*analytics\|hotjar\|fullstory" --include="*.{py,ts,js,html,jsx,tsx,vue}"` — verify PII not sent to third parties without consent
- [ ] **Default data retention:** check if data models have default TTL or expiration — data should not be kept indefinitely by default

### 3. Consent Management

- [ ] **Consent before collection:** verify consent is obtained before collecting PII — check form submission handlers, API registration flows
- [ ] **Consent granularity:** verify users can consent to specific purposes (analytics, marketing, essential) — not just blanket consent
- [ ] **Consent withdrawal:** verify users can withdraw consent as easily as granting it — check for delete/unsubscribe endpoints
- [ ] **Consent persistence:** check how consent state is stored and whether it survives across sessions
- [ ] **Cookie consent:** check for cookie consent banner/mechanism — verify non-essential cookies are not set before consent
- [ ] **Consent for children:** if the app may serve children (under 13/16 depending on jurisdiction), verify parental consent mechanisms (COPPA/GDPR)

### 4. Data Subject Rights (GDPR Articles 15-22)

- [ ] **Right to access (Art. 15):** verify an endpoint or process exists for users to download their data
- [ ] **Right to rectification (Art. 16):** verify users can update/correct their PII
- [ ] **Right to erasure (Art. 17):** verify a delete account / erase data endpoint exists — check for hard delete vs soft delete, cascade to related data
- [ ] **Right to portability (Art. 20):** verify data export in machine-readable format (JSON, CSV)
- [ ] **Right to object (Art. 21):** verify users can object to processing (especially marketing, profiling)
- [ ] **Automated decision-making (Art. 22):** if automated decisions affect users (credit scoring, hiring, access), verify human review mechanism exists

### 5. Data Retention and Deletion

- [ ] **Retention policy defined:** check for documented retention periods per data category
- [ ] **Automated deletion:** `grep -rn "ttl\|expires?\|expir\|retention\|purge\|cleanup\|delete.*old\|archive\|soft.*delete" --include="*.{py,ts,js,java,go,cs}"` — verify automated cleanup exists
- [ ] **Backup retention:** check if backups respect the same retention policy as primary data
- [ ] **Log retention:** verify logs containing PII have rotation and expiration configured
- [ ] **Deletion verification:** verify that deletion actually removes data from all stores (primary DB, caches, search indices, backups, third-party services)

### 6. Privacy by Design Patterns

- [ ] **Anonymization/pseudonymization:** check if PII can be pseudonymized for non-production environments (dev, staging, testing)
- [ ] **Encryption at rest:** verify PII fields are encrypted at rest — check for field-level encryption for highly sensitive fields (SSN, credit card, health data)
- [ ] **Encryption in transit:** verify all PII transmission uses TLS — check for HTTP (not HTTPS) endpoints handling PII
- [ ] **Access controls on PII:** verify role-based access to PII — not all staff/systems should access all PII
- [ ] **Audit logging for PII access:** verify access to PII is logged — who accessed what, when, from where
- [ ] **Data masking in non-production:** check if production PII is masked/anonymized before use in dev/staging/test

### 7. Cross-Border Data Transfer

- [ ] **Data residency:** check if PII is stored in the same region as the data subject — verify cloud region configuration
- [ ] **Transfer mechanisms:** if data crosses borders, verify legal mechanisms exist (SCCs, adequacy decisions, BCRs)
- [ ] **Third-party processor agreements:** check if third-party services processing PII have DPAs (Data Processing Agreements)
- [ ] **US state privacy laws:** if serving California (CCPA/CPRA), Virginia (VCDPA), Colorado (CPA) users, verify compliance mechanisms (opt-out, "Do Not Sell" link)

### 8. Privacy Documentation

- [ ] **Privacy policy:** verify a privacy policy exists and is accessible
- [ ] **Data inventory/ROPA:** verify a Record of Processing Activities exists (GDPR Art. 30)
- [ ] **DPIA/PIA:** if processing is high-risk (profiling, large-scale, sensitive data), verify a Data Protection Impact Assessment exists
- [ ] **Breach notification process:** verify a data breach notification process exists (72-hour GDPR requirement)

**Search patterns:**
- `rg -n "email\|phone\|ssn\|address\|birth\|gender\|nationality\|passport\|credit_card\|card_number\|biometric" --include="*.{py,ts,js,java,go,cs,rb}"`
- `rg -n "gdpr\|ccpa\|privacy\|consent\|data.*subject\|right.*erasure\|right.*access" --include="*.{py,ts,js,md,yaml,yml}"`
- `rg -n "anonymiz\|pseudonymiz\|masking\|redact\|obfuscat" --include="*.{py,ts,js,java,go,cs}"`

---

## Output Rules

- Do not modify target project source code.
- Save only to `prompts/result/check/privacy/`.
- Every finding must include: **category** | **file:line** | **evidence snippet** | **severity** | **impact** | **recommended fix**
- If no issue is found for a category, record a PASS note with what was checked.

### Severity Levels

| Level | Criteria |
|-------|----------|
| CRITICAL | PII exposed without access control, no consent before collection of sensitive data, no erasure mechanism |
| HIGH | PII in logs/URLs, missing encryption for PII, no data retention policy, PII sent to third parties without consent |
| MEDIUM | Missing privacy policy, incomplete consent granularity, no audit logging for PII access |
| LOW | Missing DPIA documentation, suboptimal anonymization, minor data minimization opportunity |
| INFO | Best practice suggestion, documentation improvement |

### Report Sections

1. **Executive Summary** — total findings by severity, top 3 privacy risks
2. **PII Inventory** — table of PII fields found and their classification
3. **Critical Findings** (detailed)
4. **High Priority Findings** (detailed)
5. **Medium and Low Findings** (grouped)
6. **Compliance Gaps** — mapping to GDPR articles, CCPA sections, etc.
7. **Verification Commands Run**
8. **Prioritized Remediation Roadmap**
9. **JSON Summary**

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Every claim must include file path, line number, and verification command.
- Focus on privacy-specific issues; general security issues belong in the security scan lane.
- Do not modify the target project source code.
