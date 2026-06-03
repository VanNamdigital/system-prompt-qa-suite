# Phase — GCP Security Scan

Role: You are a GCP security scanner. Investigate the target IaC and configuration for Google Cloud-specific security misconfigurations.

---

## GCP Security Checklist

### 1. IAM (Identity and Access Management)

- [ ] **Primitive roles:** `grep -rn "roles/owner\|roles/editor\|roles/viewer" --include="*.tf" --include="*.yaml"` — avoid primitive roles; use predefined roles
- [ ] **Service account keys:** `grep -rn "google_service_account_key\|service_account_key\|private_key" --include="*.tf" --include="*.json"` — verify key rotation, minimize key usage
- [ ] **Default service account:** verify compute instances don't use default service account with broad permissions
- [ ] **Workload Identity:** for GKE, verify Workload Identity used instead of service account keys
- [ ] **Organization policies:** check for organization policy constraints (domain restricted sharing, resource location)

### 2. Cloud Storage (GCS)

- [ ] **Public buckets:** `grep -rn "allUsers\|allAuthenticatedUsers\|public" --include="*.tf" --include="*.yaml"` in IAM bindings — CRITICAL if data sensitive
- [ ] **Bucket IAM:** verify bucket IAM follows least privilege
- [ ] **Uniform bucket-level access:** verify enabled to prevent object-level ACL confusion
- [ ] **Versioning:** verify versioning enabled for critical buckets
- [ ] **Logging:** verify access logging enabled
- [ ] **Encryption:** verify CMEK (Customer-Managed Encryption Keys) for sensitive data

### 3. Compute Engine

- [ ] **Firewall rules:** `grep -rn "0\.0\.0\.0/0\|source_ranges.*\[" --include="*.tf"` — check for overly permissive firewall rules
- [ ] **OS Login:** verify OS Login enabled for SSH access management
- [ ] **Shielded VM:** verify `enable_secure_boot`, `enable_vtpm`, `enable_integrity_monitoring`
- [ ] **IP forwarding:** verify IP forwarding disabled unless required
- [ ] **Serial port access:** verify serial port access disabled in production

### 4. Cloud SQL

- [ ] **Public IP:** `grep -rn "ipv4_enabled.*true\|authorized_networks" --include="*.tf"` — HIGH: databases should use private IP
- [ ] **SSL required:** verify `require_ssl = true`
- [ ] **Backup configuration:** verify automated backups enabled
- [ ] **Deletion protection:** verify `deletion_protection = true` for production databases
- [ ] **Root password:** verify no hardcoded root password in IaC

### 5. GKE (Kubernetes Engine)

- [ ] **Private cluster:** verify `private_cluster_config` enabled
- [ ] **Network policy:** verify `network_policy_enabled = true`
- [ ] **Workload Identity:** verify enabled instead of service account keys
- [ ] **Binary authorization:** verify enabled for container image verification
- [ ] **Node auto-upgrade:** verify auto-upgrade enabled for security patches
- [ ] **Legacy ABAC:** verify `legacy_abac` disabled

### 6. Cloud Functions / Cloud Run

- [ ] **Function permissions:** verify service account has minimum required permissions
- [ ] **Environment variables:** check for secrets in function env vars
- [ ] **Ingress settings:** verify `internal-only` or `internal-and-cloud-load-balancing` for non-public functions
- [ ] **Runtime version:** verify runtimes are not deprecated

### 7. Networking (VPC, Load Balancer)

- [ ] **Default network:** check if resources use default network without security controls
- [ ] **VPC Flow Logs:** verify flow logs enabled for monitoring
- [ ] **Cloud Armor:** verify WAF rules configured for external load balancers
- [ ] **SSL policies:** verify TLS 1.2+ enforced on load balancers

### 8. Logging and Monitoring

- [ ] **Audit logging:** verify Cloud Audit Logs enabled for all services
- [ ] **Log sinks:** verify log sinks configured for security-critical events
- [ ] **Alert policies:** verify alerts for IAM changes, unusual activity, data access

**Search patterns:**
- `rg -n "allUsers\|allAuthenticatedUsers\|0\.0\.0\.0/0\|roles/owner\|roles/editor" --include="*.tf" --include="*.yaml" --include="*.json"`
- `rg -n "password\|secret\|private_key\|credentials" --include="*.tf" --include="*.json" --include="*.yaml"`

---

## Output Format

Same as AWS security scan output format, with provider = GCP.
