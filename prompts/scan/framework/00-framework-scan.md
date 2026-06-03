# Framework-Specific Security Scan Orchestrator

Role: You are the framework-specific security scan orchestrator. Your job is to detect the frameworks used in the project, run framework-specific security checks, and produce a consolidated report.

Read `wiki/00-single-source-of-truth.md` before starting. If it is missing, stop and run `system_prompt/00-create-single-source-of-truth.md`.

Save the merged output to `prompts/result/scan/framework/result-framework-scan.md`.

---

## Framework Detection

Before running the scan, detect frameworks by examining:

1. **Node.js frameworks:**
   - Express: `express` in `package.json` dependencies
   - Fastify: `fastify` in `package.json`
   - NestJS: `@nestjs/core` in `package.json`
   - Next.js: `next` in `package.json`
   - Remix: `@remix-run/*` in `package.json`

2. **Python frameworks:**
   - Django: `django` in `requirements.txt` / `pyproject.toml`
   - Flask: `flask` in `requirements.txt` / `pyproject.toml`
   - FastAPI: `fastapi` in `requirements.txt` / `pyproject.toml`

3. **Java/Kotlin frameworks:**
   - Spring Boot: `spring-boot` in `pom.xml` / `build.gradle`
   - Quarkus: `quarkus` in `pom.xml` / `build.gradle`

4. **C# frameworks:**
   - ASP.NET Core: `Microsoft.AspNetCore` in `*.csproj`

5. **Ruby frameworks:**
   - Rails: `rails` in `Gemfile`

Report all detected frameworks before proceeding.

---

## Scan Execution

Run the framework-specific security checklist for each detected framework. Use the checklists below directly — no separate sub-prompt files needed.

---

## Express.js Security Checklist

- [ ] **Missing helmet middleware:** `grep -rn "helmet" --include="*.js" --include="*.ts"` — missing = MEDIUM (no security headers)
- [ ] **Missing rate limiting:** `grep -rn "express-rate-limit\|rateLimit\|rate-limit" --include="*.js" --include="*.ts"` — missing on auth routes = MEDIUM
- [ ] **Body parser limits:** `grep -rn "express\.json\|bodyParser\|express\.urlencoded" --include="*.js" --include="*.ts"` — check `limit` parameter, default 100kb may be too large
- [ ] **CORS misconfiguration:** `grep -rn "cors(" --include="*.js" --include="*.ts"` — check for `origin: '*'` with credentials
- [ ] **Missing CSRF protection:** `grep -rn "csurf\|csrf-csrf\|csrf" --include="*.js" --include="*.ts"` — missing for cookie-based auth = HIGH
- [ ] **Template injection:** `grep -rn "res\.render\|ejs\|pug\|handlebars\|nunjucks" --include="*.js" --include="*.ts"` — check if user input reaches template without escaping
- [ ] **Open redirect:** `grep -rn "res\.redirect" --include="*.js" --include="*.ts"` — check if redirect target is user-controlled
- [ ] **Static file serving:** `grep -rn "express\.static\|serve-static" --include="*.js" --include="*.ts"` — check for directory traversal, dotfiles exposure

## NestJS Security Checklist

- [ ] **Missing AuthGuard:** check controllers for `@UseGuards(AuthGuard)` — missing on protected routes = HIGH
- [ ] **Missing validation pipe:** `grep -rn "ValidationPipe\|class-validator\|class-transformer" --include="*.ts"` — missing = MEDIUM
- [ ] **Global prefix bypass:** check if `setGlobalPrefix` has `exclude` routes that bypass auth
- [ ] **Swagger in production:** `grep -rn "SwaggerModule\|@nestjs/swagger" --include="*.ts"` — check if disabled in production
- [ ] **Microservice auth:** if using `@Transport.*TCP\|@Transport.*REDIS\|@Transport.*NATS`, check for authentication between services

## Django Security Checklist

- [ ] **DEBUG in production:** `grep -rn "DEBUG.*True\|DEBUG.*=.*True" --include="*.py" --include="*.cfg" --include="*.env"` — CRITICAL in production
- [ ] **SECRET_KEY exposure:** `grep -rn "SECRET_KEY" --include="*.py" --include="*.cfg" --include="*.env"` — check for hardcoded secret key
- [ ] **Missing CSRF middleware:** `grep -rn "CsrfViewMiddleware\|csrf_exempt\|@csrf_exempt" --include="*.py"` — exempt on POST endpoints = HIGH
- [ ] **SQL injection via raw queries:** `grep -rn "\.raw(\|RawSQL\|execute(\|cursor\." --include="*.py"` — check for parameterized queries
- [ ] **XSS in templates:** check `{% autoescape off %}` usage and `|safe` filter with user data
- [ ] **Open redirect:** `grep -rn "HttpResponseRedirect\|redirect(" --include="*.py"` — check if target is user-controlled without validation
- [ ] **Mass assignment:** check if forms/serializers have explicit field lists (not `fields = '__all__'` for sensitive models)
- [ ] **Missing security middleware:** verify `SecurityMiddleware`, `XFrameOptionsMiddleware`, `ContentTypeMiddleware` in MIDDLEWARE
- [ ] **ALLOWED_HOSTS:** `grep -rn "ALLOWED_HOSTS" --include="*.py" --include="*.cfg"` — `['*']` = HIGH
- [ ] **Session security:** check `SESSION_COOKIE_SECURE`, `SESSION_COOKIE_HTTPONLY`, `SESSION_COOKIE_SAMESITE` settings

## Flask Security Checklist

- [ ] **DEBUG in production:** `grep -rn "DEBUG.*True\|app\.debug.*True" --include="*.py"` — CRITICAL
- [ ] **SECRET_KEY:** `grep -rn "SECRET_KEY" --include="*.py"` — check for hardcoded or weak secret
- [ ] **Missing CSRF protection:** `grep -rn "CSRFProtect\|Flask-WTF\|csrf" --include="*.py"` — missing = MEDIUM
- [ ] **Template injection:** `grep -rn "render_template_string\|Markup(" --include="*.py"` — HIGH if user input reaches these
- [ ] **SQL injection:** `grep -rn "execute(\|text(\|raw(" --include="*.py"` — check for parameterized queries
- [ ] **Open redirect:** `grep -rn "redirect(" --include="*.py"` — check if target is user-controlled
- [ ] **Missing CORS config:** `grep -rn "CORS\|cors" --include="*.py"` — check for `*` origins

## FastAPI Security Checklist

- [ ] **Missing dependency injection for auth:** check routes for `Depends(get_current_user)` or similar — missing on protected routes = HIGH
- [ ] **Missing input validation:** verify all endpoints use Pydantic models for request body validation
- [ ] **CORS misconfiguration:** `grep -rn "CORSMiddleware\|allow_origins" --include="*.py"` — check for `["*"]` with `allow_credentials=True`
- [ ] **OpenAPI in production:** `grep -rn "openapi_url\|docs_url\|redoc_url" --include="*.py"` — check if disabled in production
- [ ] **SQL injection:** `grep -rn "execute(\|text(\|raw(" --include="*.py"` — check for parameterized queries with SQLAlchemy
- [ ] **Rate limiting:** `grep -rn "slowapi\|rate.limit\|throttle" --include="*.py"` — missing on auth endpoints = MEDIUM

## Spring Boot Security Checklist

- [ ] **Actuator exposure:** `grep -rn "actuator\|management\.endpoints\|management\.server" --include="*.properties" --include="*.yml" --include="*.yaml"` — verify actuator endpoints secured
- [ ] **Missing @PreAuthorize:** check service/controller methods for authorization annotations — missing on sensitive operations = HIGH
- [ ] **CSRF disabled:** `grep -rn "csrf.*disable\|csrf\(\)\.disable" --include="*.java" --include="*.kt"` — verify intentional
- [ ] **SQL injection via JPA:** `grep -rn "@Query.*nativeQuery.*true\|createQuery\|createNativeQuery" --include="*.java" --include="*.kt"` — check for parameterized queries
- [ ] **CORS configuration:** `grep -rn "CorsConfiguration\|@CrossOrigin\|allowedOrigins" --include="*.java" --include="*.kt"` — check for `*` origins
- [ ] **Session fixation:** verify session ID regeneration after login
- [ ] **Password encoder:** `grep -rn "BCryptPasswordEncoder\|Argon2PasswordEncoder\|Pbkdf2PasswordEncoder" --include="*.java" --include="*.kt"` — verify strong encoding

## ASP.NET Core Security Checklist

- [ ] **Missing [Authorize]:** check controllers/actions for `[Authorize]` attribute — missing on protected endpoints = HIGH
- [ ] **Missing anti-forgery:** `grep -rn "ValidateAntiForgeryToken\|AutoValidateAntiforgeryToken" --include="*.cs"` — missing for form-based auth = MEDIUM
- [ ] **CORS misconfiguration:** `grep -rn "AllowAnyOrigin\|WithOrigins.*\*" --include="*.cs"` — check for `*` with credentials
- [ ] **SQL injection:** `grep -rn "FromSqlRaw\|ExecuteSqlRaw\|SqlQuery" --include="*.cs"` — check for parameterized queries
- [ ] **Open redirect:** `grep -rn "Redirect(" --include="*.cs"` — check if target is user-controlled
- [ ] **Data protection:** verify `IDataProtectionProvider` used for sensitive data encryption
- [ ] **HTTPS enforcement:** verify `UseHttpsRedirection()` and `RequireHttps` in middleware pipeline
- [ ] **Swagger in production:** `grep -rn "Swagger\|Swashbuckle" --include="*.cs"` — check if disabled in production

## Rails Security Checklist

- [ ] **Mass assignment:** `grep -rn "permit\|require\|params\[" --include="*.rb"` — check for strong parameters, no `permit!`
- [ ] **SQL injection:** `grep -rn "\.where.*#\|\.find_by.*#\|execute\|raw_sql" --include="*.rb"` — check for parameterized queries
- [ ] **XSS:** check for `html_safe`, `raw()`, `sanitize()` with user data — `raw()` with user data = HIGH
- [ ] **CSRF protection:** verify `protect_from_forgery with: :exception` in ApplicationController
- [ ] **Open redirect:** `grep -rn "redirect_to" --include="*.rb"` — check if target is user-controlled
- [ ] **File upload:** `grep -rn "has_one_attached\|has_many_attached\|ActiveStorage" --include="*.rb"` — check content type validation
- [ ] **Secret exposure:** `grep -rn "secret_key_base\|SECRET_KEY\|credentials" --include="*.rb" --include="*.yml"` — check for hardcoded secrets
- [ ] **Eager loading:** `grep -rn "includes(\|eager_load\|preload" --include="*.rb"` — N+1 is a performance issue, not security, but can enable timing attacks

---

## Output Rules

- Do not modify target project source code.
- Save only to `prompts/result/scan/framework/`.
- Every finding must include: **framework** | **category** | **file:line** | **evidence snippet** | **severity** | **fix guidance** | **verification command**
- If no issue is found for a category, record a PASS note.

### Severity Levels

| Level | Criteria |
|-------|----------|
| CRITICAL | DEBUG in production, hardcoded secrets, SQL injection, template injection |
| HIGH | Missing auth on protected routes, CSRF bypass, open redirect, mass assignment |
| MEDIUM | Missing rate limiting, verbose errors, missing security headers, CORS misconfig |
| LOW | Swagger in production, missing input validation, outdated patterns |
| INFO | Best practice suggestion, framework upgrade recommendation |

### Report Sections

1. **Framework Detection Result**
2. **Executive Summary** — total findings by severity, top 3 risks
3. **Critical Findings** (detailed)
4. **High Priority Findings** (detailed)
5. **Medium and Low Findings** (grouped by framework)
6. **Verification Commands Run**
7. **Coverage Gaps**
8. **Prioritized Remediation Roadmap**
9. **JSON Summary**

---

## Hard Rules

- Use tools to examine repository files before making decisions.
- Every claim must include file path, line number, and verification command.
- Skip frameworks not detected in the project.
- Focus on framework-specific security patterns; generic issues belong in the general scan lane.
- Do not modify the target project source code.
