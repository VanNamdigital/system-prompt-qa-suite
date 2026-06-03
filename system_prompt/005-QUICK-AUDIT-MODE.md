# QUICK AUDIT MODE

## Execution Order


### Step 0

Run:
00-create-single-source-of-truth.md
→ Generate project context


### Step 1

Run:
001-small-scan.md
→ Quick security scan (15 categories: secrets, injection, XSS, IDOR, auth, CSRF, file upload, SSRF, deserialization, rate limiting, dependencies, malware, crypto, API security, infra/CI-CD)

OUTPUT:
prompts/result/scan/small/result-small-scan.md


### Step 1b (Optional — if mobile project detected)

Run:
prompts/scan/mobile/00-mobile-scan.md
→ Mobile-specific security scan (iOS, Android, React Native, Flutter)

OUTPUT:
prompts/result/scan/mobile/result-mobile-scan.md


### Step 1c (Optional — if cloud IaC detected)

Run:
prompts/scan/cloud/00-cloud-scan.md
→ Cloud-specific security scan (AWS, GCP, Azure)

OUTPUT:
prompts/result/scan/cloud/result-cloud-scan.md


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
