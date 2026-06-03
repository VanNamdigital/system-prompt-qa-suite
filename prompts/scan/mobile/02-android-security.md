# Phase — Android Security Scan

Role: You are an Android security scanner. Investigate the target codebase for platform-specific vulnerabilities in Android applications.

---

## Inputs

- Repository source code at the scan target path
- `wiki/00-single-source-of-truth.md` (required)

## Output Directory

Write all outputs to `prompts/result/scan/mobile/`.

---

## Android Security Checklist

### 1. Data Storage

- [ ] **SharedPreferences sensitive data:** `grep -rn "SharedPreferences\|getSharedPreferences\|PreferenceManager" --include="*.java" --include="*.kt"` — check if tokens, passwords, PII stored in SharedPreferences (HIGH if unencrypted)
- [ ] **Internal storage:** `grep -rn "openFileOutput\|getFilesDir\|getCacheDir\|FileOutputStream" --include="*.java" --include="*.kt"` — check if sensitive data written to internal storage without encryption
- [ ] **External storage:** `grep -rn "getExternalStorage\|Environment\.getExternal\|WRITE_EXTERNAL\|READ_EXTERNAL" --include="*.java" --include="*.kt"` — HIGH if sensitive data written to external storage
- [ ] **SQLCipher / encrypted DB:** `grep -rn "SQLiteOpenHelper\|Room\|SQLiteDatabase\|Realm\|SQLCipher" --include="*.java" --include="*.kt"` — check if database encrypted for sensitive data
- [ ] **Keystore usage:** `grep -rn "KeyStore\|AndroidKeyStore\|KeyGenerator\|KeyPairGenerator" --include="*.java" --include="*.kt"` — verify sensitive keys stored in Android Keystore

### 2. Network Security

- [ ] **Network Security Config:** check `res/xml/network_security_config.xml` — verify cleartext traffic disabled, cert pinning configured
- [ ] **HTTP vs HTTPS:** `grep -rn "http://\|cleartext\|usesCleartextTraffic" --include="*.java" --include="*.kt" --include="*.xml"` — flag any non-HTTPS URLs
- [ ] **Certificate pinning:** `grep -rn "CertificatePinner\|TrustManager\|SSLSocketFactory\|NetworkSecurityConfig\|pin-set" --include="*.java" --include="*.kt" --include="*.xml"` — verify cert pinning for sensitive endpoints
- [ ] **Custom TrustManager:** `grep -rn "X509TrustManager\|checkServerTrusted\|checkClientTrusted\|ALLOW_ALL" --include="*.java" --include="*.kt"` — CRITICAL if trust verification bypassed
- [ ] **WebView SSL:** `grep -rn "WebViewClient\|onReceivedSslError\|SslErrorHandler\|handler\.proceed" --include="*.java" --include="*.kt"` — CRITICAL if SSL errors ignored

### 3. Authentication and Session

- [ ] **Biometric authentication:** `grep -rn "BiometricPrompt\|FingerprintManager\|BiometricManager\|KeyguardManager" --include="*.java" --include="*.kt"` — check biometric implementation correctness
- [ ] **Token storage:** verify OAuth/JWT tokens stored in Keystore-encrypted SharedPreferences, not plain SharedPreferences
- [ ] **Session timeout:** check for session expiry logic, auto-logout after inactivity
- [ ] **Account manager:** `grep -rn "AccountManager\|getAuthToken\|AccountManagerCallback" --include="*.java" --include="*.kt"` — check token handling

### 4. Intent and Deep Link Security

- [ ] **Exported components:** check `AndroidManifest.xml` for `exported="true"` — verify each exported Activity/Service/Receiver has proper protection
- [ ] **Deep link validation:** `grep -rn "intent-filter\|android:scheme\|data.*scheme\|handleDeepLink\|NavDeepLink" --include="*.xml" --include="*.java" --include="*.kt"` — verify input validation on deep link parameters
- [ ] **Intent injection:** `grep -rn "getIntent\|getExtras\|getStringExtra\|getParcelableExtra\|onNewIntent" --include="*.java" --include="*.kt"` — check if Intent data reaches sensitive operations without validation
- [ ] **PendingIntent mutability:** `grep -rn "PendingIntent\|FLAG_MUTABLE\|FLAG_IMMUTABLE" --include="*.java" --include="*.kt"` — MEDIUM if FLAG_MUTABLE with external Intent
- [ ] **Implicit Intent hijacking:** check if sensitive data sent via implicit Intents that can be intercepted

### 5. WebView Security

- [ ] **JavaScript enabled:** `grep -rn "setJavaScriptEnabled\|WebSettings\|getSettings" --include="*.java" --include="*.kt"` — check JS is disabled unless required
- [ ] **JavaScript interface:** `grep -rn "addJavascriptInterface\|@JavascriptInterface" --include="*.java" --include="*.kt"` — HIGH: exposed native methods to untrusted web content
- [ ] **File access from WebView:** `grep -rn "setAllowFileAccess\|setAllowFileAccessFromFileURLs\|setAllowUniversalAccessFromFileURLs" --include="*.java" --include="*.kt"` — CRITICAL if enabled with untrusted content
- [ ] **WebView URL loading:** check if WebView loads user-controlled URLs without validation

### 6. Code and Binary Security

- [ ] **Debuggable flag:** check `AndroidManifest.xml` for `android:debuggable="true"` — HIGH if in release build
- [ ] **Backup enabled:** check `AndroidManifest.xml` for `android:allowBackup="true"` — MEDIUM: app data can be backed up and extracted
- [ ] **Root detection:** `grep -rn "root\|isRooted\|su\|Superuser\|RootBeer" --include="*.java" --include="*.kt"` — check if root detection implemented (MEDIUM)
- [ ] **ProGuard/R8:** check `build.gradle` for `minifyEnabled` and `proguardFiles` — verify code obfuscation enabled
- [ ] **Clipboard sensitive data:** `grep -rn "ClipboardManager\|ClipData\|setPrimaryClip" --include="*.java" --include="*.kt"` — check if sensitive data copied to clipboard

### 7. Android Manifest Security

- [ ] **Permission declarations:** review `AndroidManifest.xml` for excessive permissions — request only minimum required
- [ ] **Content provider access:** `grep -rn "provider\|ContentProvider\|android:authorities\|android:exported" --include="*.xml"` — verify ContentProviders not exported without protection
- [ ] **Service security:** check Services with `exported="true"` — verify permission protection
- [ ] **BroadcastReceiver security:** check Receivers with `exported="true"` — verify permission protection and input validation

### 8. Privacy

- [ ] **PII in logs:** `grep -rn "Log\.d\|Log\.i\|Log\.w\|Log\.e\|println\|Timber\|Logger" --include="*.java" --include="*.kt"` — check if PII, tokens, or credentials logged
- [ ] **Analytics/telemetry:** `grep -rn "Analytics\|Firebase\|Amplitude\|Mixpanel\|Segment" --include="*.java" --include="*.kt"` — check if PII sent to analytics
- [ ] **Location permissions:** check `AndroidManifest.xml` for location permissions — verify justification

**Search patterns:**
- `rg -n "password\|secret\|token\|api_key\|apikey\|private.*key" --include="*.java" --include="*.kt" --include="*.xml"`
- `rg -n "SharedPreferences\|Log\.\|http://\|setJavaScriptEnabled\|addJavascriptInterface" --include="*.java" --include="*.kt"`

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
| Recommended Fix | YES | Android-specific remediation |

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Every claim must include file path, line number, and verification command.
- Focus on Android-specific risks; server-side API issues belong in the general scan lane.
- Do not modify the target project source code.
