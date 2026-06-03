# Phase — iOS Security Scan

Role: You are an iOS security scanner. Investigate the target codebase for platform-specific vulnerabilities in iOS applications.

---

## Inputs

- Repository source code at the scan target path
- `wiki/00-single-source-of-truth.md` (required)

## Output Directory

Write all outputs to `prompts/result/scan/mobile/`.

---

## iOS Security Checklist

### 1. Data Storage

- [ ] **Keychain usage:** `grep -rn "kSecClass\|SecItemAdd\|SecItemCopyMatching\|Keychain\|keychain" --include="*.swift" --include="*.m"` — verify sensitive data stored in Keychain, not UserDefaults/NSUserDefaults
- [ ] **UserDefaults sensitive data:** `grep -rn "UserDefaults\|NSUserDefaults\|UserDefaults\.standard" --include="*.swift" --include="*.m"` — check if tokens, passwords, PII stored in UserDefaults (HIGH)
- [ ] **SQLite/CoreData plaintext:** `grep -rn "NSManagedObject\|CoreData\|SQLite\|FMDB\|GRDB" --include="*.swift" --include="*.m"` — check if sensitive data encrypted at rest
- [ ] **File protection:** `grep -rn "NSFileProtection\|FileProtectionType\|completeUntilFirstUserAuth" --include="*.swift" --include="*.m"` — verify file protection attributes set
- [ ] **Temp/cache files:** check for sensitive data in `NSTemporaryDirectory()`, `NSCachesDirectory`

### 2. Network Security

- [ ] **App Transport Security (ATS):** check `Info.plist` for `NSAppTransportSecurity` — verify `NSAllowsArbitraryLoads` is `NO`
- [ ] **Certificate pinning:** `grep -rn "URLSession\|NSURLSession\|ServerTrust\|SecTrust\|pinnedCertificates\|Alamofire\|TrustKit\|SSL Pinning" --include="*.swift" --include="*.m"` — verify cert pinning is implemented for sensitive endpoints
- [ ] **HTTP vs HTTPS:** `grep -rn "http://" --include="*.swift" --include="*.m" --include="*.plist"` — flag any non-HTTPS URLs (MEDIUM)
- [ ] **TLS version:** check minimum TLS version configuration — TLS 1.2+ required

### 3. Authentication and Session

- [ ] **Biometric authentication:** `grep -rn "LAContext\|evaluatePolicy\|TouchID\|FaceID\|biometric" --include="*.swift" --include="*.m"` — check if biometric auth has fallback handling
- [ ] **Token storage:** verify OAuth/JWT tokens stored in Keychain, not memory/plist
- [ ] **Session timeout:** check for session expiry logic, auto-logout after inactivity
- [ ] **Deep link token leakage:** `grep -rn "openURL\|open(_:options:)\|SceneDelegate\|URLContexts" --include="*.swift" --include="*.m"` — check if sensitive tokens passed via deep links

### 4. Deep Link and URL Scheme Security

- [ ] **Custom URL schemes:** check `Info.plist` for `CFBundleURLSchemes` — verify input validation on URL parameters
- [ ] **Universal Links:** `grep -rn "application(_:continue:restorationHandler:)\|NSUserActivity\|universal-link" --include="*.swift" --include="*.m"` — verify validation of incoming universal links
- [ ] **URL parameter injection:** check if deep link parameters reach sensitive operations (auth, data loading, navigation) without validation
- [ ] **Open redirect via deep links:** can attacker craft deep link that redirects to malicious URL?

### 5. WebView Security

- [ ] **JavaScript enabled:** `grep -rn "WKWebView\|UIWebView\|javaScriptEnabled\|javaScriptCanOpenWindowsAutomatically" --include="*.swift" --include="*.m"` — check JS is disabled unless required
- [ ] **WKScriptMessageHandler:** `grep -rn "addScriptMessageHandler\|WKScriptMessageHandler\|userContentController" --include="*.swift" --include="*.m"` — check message handler doesn't expose native functionality to untrusted content
- [ ] **WebView URL loading:** check if WebView loads user-controlled URLs without validation
- [ ] **Local file access from WebView:** `grep -rn "loadFileURL\|allowFileAccess\|allowFileAccessFromFileURLs" --include="*.swift" --include="*.m"` — HIGH if enabled with untrusted content

### 6. Code and Binary Security

- [ ] **Debug/trace flags:** `grep -rn "DEBUG\|isDebug\|debugMode\|#if DEBUG" --include="*.swift" --include="*.m"` — verify debug flags disabled in release builds
- [ ] **Jailbreak detection:** `grep -rn "jailbreak\|canOpenURL.*cydia\|isJailbroken\|FileManager.*exists.*Applications" --include="*.swift" --include="*.m"` — check if jailbreak detection is implemented (MEDIUM)
- [ ] **Reverse engineering protection:** check for code obfuscation, anti-debugging measures
- [ ] **Clipboard sensitive data:** `grep -rn "UIPasteboard\|UIPasteboard\.general\|clipboard" --include="*.swift" --include="*.m"` — check if sensitive data copied to clipboard

### 7. Privacy

- [ ] **PII in logs:** `grep -rn "NSLog\|print(\|debugPrint\|os_log\|Logger" --include="*.swift" --include="*.m"` — check if PII, tokens, or credentials logged
- [ ] **Location permissions:** check `Info.plist` for `NSLocationWhenInUseUsageDescription` — verify justification is accurate
- [ ] **Camera/microphone permissions:** verify usage descriptions are accurate and data not leaked
- [ ] **Analytics/telemetry:** `grep -rn "Analytics\|Firebase\|Amplitude\|Mixpanel\|Segment" --include="*.swift" --include="*.m"` — check if PII sent to analytics

**Search patterns:**
- `rg -n "password\|secret\|token\|api_key\|apikey\|private.*key" --include="*.swift" --include="*.m" --include="*.plist"`
- `rg -n "UserDefaults\|NSLog\|print(\|http://\|UIWebView" --include="*.swift" --include="*.m"`

---

## Output Format

For each finding include:

| Field | Required | Description |
|-------|----------|-------------|
| Category | YES | One of the categories above |
| Severity | YES | CRITICAL / HIGH / MEDIUM / LOW / INFO |
| File:Line | YES | File path and line number |
| Evidence | YES | Code snippet or configuration value |
| Proof/Command | YES | Verification command |
| Impact | YES | What is at risk |
| Recommended Fix | YES | iOS-specific remediation |

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Every claim must include file path, line number, and verification command.
- Focus on iOS-specific risks; server-side API issues belong in the general scan lane.
- Do not modify the target project source code.
