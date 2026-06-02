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
Phase 3 → prompts/scan/full/04-validation.md                (sequential)
Phase 4 → prompts/scan/full/05-attack-path.md               (sequential)
Phase 5 → prompts/scan/full/06-report-assembly.md           (sequential)
```

OUTPUT:
prompts/result/scan/full/result-full-scan.md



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



### STEP 3

Validate report freshness

Check:
- git HEAD
- latest commit hash
- modified files
- branch state
- report timestamps



### STEP 4

Merge all outputs

Generate:
prompts/final/00-final-full-check.md


→ Include:
- Production readiness
- Security summary
- Compliance summary
- Architecture validation
- Risk assessment
