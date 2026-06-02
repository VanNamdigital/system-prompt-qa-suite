# QUICK AUDIT MODE

## Execution Order


### Step 0

Run:
00-create-single-source-of-truth.md
→ Generate project context


### Step 1

Run:
001-small-scan.md
→ Quick security scan

OUTPUT:
prompts/result/scan/small/result-small-scan.md


### Step 2

Run:
002-small-check.md
→ Quick system validation

OUTPUT:
prompts/result/check/small/result-small-check.md


### Step 3

Merge results

Generate:
prompts/final/00-final-small-check.md
