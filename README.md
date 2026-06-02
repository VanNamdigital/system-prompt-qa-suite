<div align="center">

# 🛡️ System Prompt QA Suite

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-Repo-black?logo=github)](https://github.com/VanNamdigital/system-prompt-qa-suite)
[![Prompts](https://img.shields.io/badge/Prompts-30+-purple.svg)](#-prompt-roles)
[![Audit Modes](https://img.shields.io/badge/Modes-2-green.svg)](#-audit-modes)
[![Security Phases](https://img.shields.io/badge/Security_Phases-5-orange.svg)](#-full-scan-architecture)
[![Check Categories](https://img.shields.io/badge/Check_Categories-20+-teal.svg)](#-full-check-categories)
[![Compliance](https://img.shields.io/badge/Compliance-OWASP%20%7C%20PCI%20%7C%20HIPAA%20%7C%20GDPR%20%7C%20SOC2-red.svg)](#-compliance--standards)
[![AI Powered](https://img.shields.io/badge/AI-Powered-brightgreen.svg)](#-how-to-use)

**A comprehensive, structured prompt system for automated security scanning, quality checking, and production-readiness review on any software project.**

`security scan` `quality check` `threat model` `compliance` `incremental audit` `AI-assisted`

---

</div>

## ✨ Highlights

- 🔍 **Two Audit Modes** — Quick Audit (fast) and Full Audit (comprehensive)
- 🔄 **Standardized Flow** — scan → check → report
- 📊 **Incremental Updates** — Smart diff-based reporting that tracks changes over time
- 🏗️ **Multi-Lane Coverage** — Security, quality, compliance, frontend, language-specific, project-type-specific
- 🚨 **Severity Tracking** — Unified `CRITICAL` / `HIGH` / `MEDIUM` / `LOW` / `INFO` system
- 📜 **History Preservation** — Never lose previous scan results

---

## 📑 Table of Contents

- [📁 Directory Structure](#-directory-structure)
- [🎭 Audit Modes](#-audit-modes)
- [📋 Prompt Roles](#-prompt-roles)
- [⚙️ Execution Flow](#️-execution-flow)
- [📏 Global Rules](#-global-rules)
- [🔄 Incremental Update Logic](#-incremental-update-logic)
- [🚨 Severity System](#-severity-system)
- [🔍 Scan vs Check](#-scan-vs-check)
- [📋 Compliance & Standards](#-compliance--standards)
- [🚀 How to Use](#-how-to-use)
- [📄 License](#-license)

---

## 📁 Directory Structure

```
system-prompt-qa-suite/
│
├── 🎯 system_prompt/                            ← Orchestrator prompts (run in order)
│   ├── 00-create-single-source-of-truth.md       # 📝 Generate project context
│   ├── 001-small-scan.md                         # ⚡ Quick security scan
│   ├── 002-small-check.md                        # ⚡ Quick system check
│   ├── 003-full-scan.md                          # 🔬 Full security scan
│   ├── 004-full-check.md                         # 🔬 Full system check
│   ├── 005-QUICK-AUDIT-MODE.md                   # 🏃 Quick audit flow
│   └── 006-FULL-AUDIT-MODE.md                    # 🏋️ Full audit flow
│
├── 📦 prompts/
│   ├── 🔍 scan/
│   │   ├── full/                                 # Full Scan Architecture
│   │   │   ├── 00-full-scan.md                   # 🎬 Orchestrator entry point
│   │   │   ├── 01-threat-model.md                # 🛡️ Phase 1: Threat Model
│   │   │   ├── 03-discovery-a-*.md               # 🔎 Phase 2A: Injection, XSS, IDOR
│   │   │   ├── 03-discovery-b-*.md               # 🔎 Phase 2B: Auth, Session, SSRF
│   │   │   ├── 03-discovery-c-*.md               # 🔎 Phase 2C: File, Crypto, Logic
│   │   │   ├── 03-discovery-d-*.md               # 🔎 Phase 2D: Secrets, Infra, Exfil
│   │   │   ├── 04-validation.md                  # ✅ Phase 3: Validation
│   │   │   ├── 05-attack-path.md                 # 🗺️ Phase 4: Attack-Path
│   │   │   ├── 06-report-assembly.md             # 📊 Phase 5: Report Assembly
│   │   │   └── references/
│   │   │       └── discovery-guidance.md         # 📖 Shared discovery rules
│   │   └── small/
│   │       └── 00-small-scan.md                  # ⚡ Quick scan categories
│   │
│   ├── ✅ check/
│   │   ├── full/
│   │   │   ├── 00-full-check.md                  # 20 system check categories
│   │   │   ├── 01-project-type-scan.md           # 🏗️ Project-type checks
│   │   │   ├── 02-language-specific-scan.md      # 💻 Language-specific checks
│   │   │   ├── 03-compliance-scan.md             # 📋 Compliance checks
│   │   │   └── 04-frontend-check.md              # 🎨 Frontend checks
│   │   └── small/
│   │       └── 00-small-check.md                 # ⚡ 12 quick check categories
│   │
│   ├── 📁 result/                                # Scan/check outputs
│   ├── 📊 report/                                # Reports
│   └── 📄 final/
│       ├── 00-final-small-check.md               # Quick Audit final report
│       └── 00-final-full-check.md                # Full Audit final report
│
└── 📚 wiki/
    └── 00-single-source-of-truth.md              # Generated project context
```

---

## 🎭 Audit Modes

<table>
<tr>
<td width="50%">

### ⚡ Quick Audit

> Fast, lightweight scan for rapid feedback.

- 12 security categories
- 12 quality categories
- ~5 minutes to complete
- Great for CI/CD pipelines

</td>
<td width="50%">

### 🏋️ Full Audit

> Deep, comprehensive analysis for production readiness.

- 5-phase security scan (21 areas)
- 20+ system check categories
- Threat modeling + attack paths
- Compliance (OWASP, PCI, HIPAA, GDPR, SOC 2)

</td>
</tr>
</table>

---

## 📋 Prompt Roles

### 🎯 System Prompts (Orchestrators — `system_prompt/`)

| # | File | 🎭 Role | 📤 Output |
|---|------|---------|----------|
| 0 | `00-create-single-source-of-truth.md` | 📝 Generate project context | `wiki/00-single-source-of-truth.md` |
| 1 | `001-small-scan.md` | ⚡ Quick security scan (12 categories) | `prompts/result/scan/small/` |
| 2 | `002-small-check.md` | ⚡ Quick system check (12 categories) | `prompts/result/check/small/` |
| 3 | `003-full-scan.md` | 🔬 Full security scan (5 phases, 21 areas) | `prompts/result/scan/full/` |
| 4 | `004-full-check.md` | 🔬 Full system check (20 + extended) | `prompts/result/check/full/` |
| 5 | `005-QUICK-AUDIT-MODE.md` | 🏃 Quick audit flow | `prompts/final/00-final-small-check.md` |
| 6 | `006-FULL-AUDIT-MODE.md` | 🏋️ Full audit flow | `prompts/final/00-final-full-check.md` |

### ✅ Full Check Prompts (`prompts/check/full/`)

| File | 🎭 Role |
|------|---------|
| `00-full-check.md` | 📋 20 system check categories |
| `01-project-type-scan.md` | 🏗️ Project-type-specific checks |
| `02-language-specific-scan.md` | 💻 Language-specific checks |
| `03-compliance-scan.md` | 📋 OWASP, PCI DSS, HIPAA, GDPR, SOC 2 |
| `04-frontend-check.md` | 🎨 Frontend (Performance, A11y, SEO, UX) |

### 🔍 Full Scan Prompts (`prompts/scan/full/`)

| File | 🎭 Role |
|------|---------|
| `00-full-scan.md` | 🎬 5-phase entry point |
| `01-threat-model.md` | 🛡️ Phase 1: Threat Model |
| `03-discovery-a/b/c/d-*.md` | 🔎 Phase 2: Finding Discovery (parallel) |
| `04-validation.md` | ✅ Phase 3: Validation |
| `05-attack-path.md` | 🗺️ Phase 4: Attack-Path Analysis |
| `06-report-assembly.md` | 📊 Phase 5: Report Assembly |

---

## ⚙️ Execution Flow

### ⚡ QUICK AUDIT MODE

```mermaid
flowchart LR
    A["📝 Step 0<br/>Create Context"] --> B["🔍 Step 1<br/>Small Scan"]
    B --> C["✅ Step 2<br/>Small Check"]
    C --> D["📊 Step 3<br/>Final Report"]
    style A fill:#4CAF50,color:#fff
    style B fill:#FF9800,color:#fff
    style C fill:#2196F3,color:#fff
    style D fill:#9C27B0,color:#fff
```

Run `system_prompt/005-QUICK-AUDIT-MODE.md`:

```
📝 Step 0: 00-create-single-source-of-truth.md  → Generate context
🔍 Step 1: 001-small-scan.md                     → Quick security scan
✅ Step 2: 002-small-check.md                    → Quick system check
📊 Step 3: Merge → 00-final-small-check.md       → Final report
```

### 🏋️ FULL AUDIT MODE

```mermaid
flowchart TD
    A["📝 Step 0: Create Context"] --> B["🔍 Step 1: Full Security Scan"]
    B --> B1["🛡️ Phase 1: Threat Model"]
    B1 --> B2["🔎 Phase 2: Discovery<br/>(4 parallel lanes)"]
    B2 --> B3["✅ Phase 3: Validation"]
    B3 --> B4["🗺️ Phase 4: Attack Path"]
    B4 --> B5["📊 Phase 5: Report Assembly"]
    B5 --> C["✅ Step 2: Full System Check"]
    C --> C1["📋 20 Categories"]
    C1 --> C2["🏗️ Project-Type Scan"]
    C2 --> C3["💻 Language Scan"]
    C3 --> C4["📋 Compliance Scan"]
    C4 --> C5["🎨 Frontend Scan"]
    C5 --> D["🔄 Step 3: Validate Freshness"]
    D --> E["📄 Step 4: Final Report"]
    style A fill:#4CAF50,color:#fff
    style B fill:#FF5722,color:#fff
    style C fill:#2196F3,color:#fff
    style D fill:#FF9800,color:#fff
    style E fill:#9C27B0,color:#fff
```

Run `system_prompt/006-FULL-AUDIT-MODE.md`:

```
📝 STEP 0: 00-create-single-source-of-truth.md  → Generate context

🔍 STEP 1: 003-full-scan.md                      → Full security scan
  🛡️  Phase 1: 01-threat-model.md                 (sequential)
  🔎  Phase 2: 03-discovery-a/b/c/d-*.md          (parallel → merge)
  ✅  Phase 3: 04-validation.md                   (sequential)
  🗺️  Phase 4: 05-attack-path.md                  (sequential)
  📊  Phase 5: 06-report-assembly.md              (sequential)
  → result/result-full-scan.md

✅ STEP 2: 004-full-check.md                     → Full system check
  📋  00-full-check.md                            → 20 system check categories
  🏗️  01-project-type-scan.md                     → Project-type scan
  💻  02-language-specific-scan.md                → Language-specific scan
  📋  03-compliance-scan.md                       → Compliance scan
  🎨  04-frontend-check.md                        → Frontend check
  → result/result-full-check.md

🔄 STEP 3: Validate report freshness              → Check git state

📄 STEP 4: Merge → 00-final-full-check.md        → Final report
```

---

## 📏 Global Rules

### 📌 Rule 1 — Single Source of Truth (MANDATORY)

> Before running **ANY** prompt, check if `wiki/00-single-source-of-truth.md` exists.

| Condition | Action |
|-----------|--------|
| ❌ NOT exists | Create it first using `00-create-single-source-of-truth.md` |
| ✅ Exists | Reuse existing context |

### 📌 Rule 2 — Report Freshness

> Before generating **ANY** report/check/result file, verify freshness:

- 📅 File creation date & last modified date
- 🔀 Latest git commit, branch status, changed files
- 📍 Current HEAD version
- ⚠️ If outdated → Re-run **FULL** scan/check flow
- 🎯 Always prioritize latest source code state

---

## 🔄 Incremental Update Logic

```mermaid
flowchart TD
    A["📁 Previous report exists?"] -->|YES| B["📖 Read old report<br/>→ INCREMENTAL mode"]
    A -->|NO| C["🆕 FULL SCAN mode"]
    B --> D["🔍 Run current scan/check"]
    C --> D
    D --> E{"🔍 Compare findings"}
    E -->|New| F["➕ Mark [+]"]
    E -->|Resolved| G["➖ Mark [-]"]
    E -->|Changed severity| H["🔀 Mark [~]"]
    E -->|Unchanged| I["➡️ Keep as-is"]
    F --> J["📊 Generate Change Summary"]
    G --> J
    H --> J
    I --> J
    J --> K["💾 Save updated report"]
    style A fill:#607D8B,color:#fff
    style F fill:#4CAF50,color:#fff
    style G fill:#F44336,color:#fff
    style H fill:#FF9800,color:#fff
    style I fill:#9E9E9E,color:#fff
```

All prompts support incremental updates:

```
📁 1. Check if previous report exists?
   ├── YES → Read old report → Store PREVIOUS_CONTEXT → Mode: INCREMENTAL
   └── NO  → Mode: FULL SCAN

🔍 2. Run current scan/check → CURRENT_RESULTS

🔎 3. Compare findings:
   ├── New finding       → Mark [+]
   ├── Missing finding   → Mark [-] (Resolved)
   ├── Changed severity  → Mark [~]
   └── Unchanged         → Keep as-is

📊 4. Generate Change Summary + Scan History

💾 5. Save updated report
```

---

## 🚨 Severity System

| Level | 🔍 Scan | ✅ Check | 📄 Final (Production) |
|:-----:|---------|---------|----------------------|
| 🔴 **CRITICAL** | RCE, credential exposure, SQL injection | Data loss, broken SLA | **CLASS A — BLOCKER** |
| 🟠 **HIGH** | XSS, IDOR, SSRF, hardcoded secrets | Breaks core workflow | **CLASS A — BLOCKER** |
| 🟡 **MEDIUM** | Missing rate limit, weak crypto | Degrades experience | **CLASS B — IMPORTANT** |
| 🔵 **LOW** | Missing cookie flags, debug endpoint | Cosmetic, docs-only | **CLASS C — NICE TO HAVE** |
| ⚪ **INFO** | Observation, hardening suggestion | Non-blocking improvement | **CLASS C — NICE TO HAVE** |

---

## 🔍 Scan vs Check

<table>
<tr>
<th width="50%">

🔍 SCAN (Security)

</th>
<th width="50%">

✅ CHECK (Quality)

</th>
</tr>
<tr>
<td>

**🎯 Goal:** Find vulnerabilities & exploits

**🔎 Focus:** Attacks, exploits, attack surfaces

**📤 Output:** Attack scenarios, exploit paths

**💡 Examples:** SQL injection, XSS, hardcoded secrets

</td>
<td>

**🎯 Goal:** Assess quality & maintainability

**🔎 Focus:** Logic, performance, UX, maintainability

**📤 Output:** Impact analysis, remediation

**💡 Examples:** N+1 query, missing pagination, poor UX

</td>
</tr>
</table>

---

## 📋 Compliance & Standards

This suite covers checks against major security and compliance frameworks:

| Framework | Coverage |
|-----------|----------|
| 🛡️ **OWASP Top 10** | Injection, XSS, IDOR, SSRF, broken auth |
| 💳 **PCI DSS** | Payment data protection, encryption standards |
| 🏥 **HIPAA** | Health data privacy, access controls |
| 🇪🇺 **GDPR** | Data protection, consent, right to erasure |
| 📊 **SOC 2** | Security, availability, processing integrity |

---

## 🚀 How to Use

### ⚡ Quick Start

```bash
# 1️⃣ Clone this suite
git clone https://github.com/VanNamdigital/system-prompt-qa-suite.git

# 2️⃣ Run the appropriate audit mode with your AI assistant

# 🏃 Quick Audit (fast feedback)
#    → Run: system_prompt/005-QUICK-AUDIT-MODE.md

# 🏋️ Full Audit (comprehensive)
#    → Run: system_prompt/006-FULL-AUDIT-MODE.md

# 3️⃣ Review the generated report
#    → Check: prompts/final/
```

### 🔄 Incremental Scans

Run the same audit mode again after making changes. The system will automatically detect and report:

| Change Type | Indicator |
|-------------|-----------|
| 🆕 New issues found | `[+]` |
| ✅ Issues resolved | `[-]` |
| 🔀 Severity changes | `[~]` |
| 📈 Trend analysis | Automatic |

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report issues
- 💡 Suggest new prompt categories
- 🔧 Submit pull requests
- 📖 Improve documentation

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with 🛡️ by [VanNamdigital](https://github.com/VanNamdigital)**

📦 [GitHub Repository](https://github.com/VanNamdigital/system-prompt-qa-suite)

⭐ Star this repo if you find it useful!

</div>