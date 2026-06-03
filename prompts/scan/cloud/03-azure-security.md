# Phase — Azure Security Scan

Role: You are an Azure security scanner. Investigate the target IaC and configuration for Azure-specific security misconfigurations.

---

## Azure Security Checklist

### 1. Azure AD / RBAC

- [ ] **Owner role assignments:** `grep -rn "Owner\|Contributor\|8e3af655-a8ff-443c-a75c-2fe8c4bcb635\|b24988ac-6180-42a0-ab88-20f7382dd24c" --include="*.tf" --include="*.json"` — verify least privilege
- [ ] **Service principal secrets:** `grep -rn "azuread_application_password\|service_principal_password\|client_secret" --include="*.tf" --include="*.json"` — verify key rotation, minimize secret usage
- [ ] **Managed Identity:** verify Managed Identity used instead of service principal secrets where possible
- [ ] **MFA enforcement:** verify MFA enabled for all users, especially privileged accounts
- [ ] **Conditional Access:** check for conditional access policies restricting access

### 2. Storage Accounts

- [ ] **Public access:** `grep -rn "allow_blob_public_access.*true\|public_network_access_enabled.*true" --include="*.tf"` — CRITICAL if data sensitive
- [ ] **HTTPS only:** verify `enable_https_traffic_only = true`
- [ ] **Encryption:** verify encryption at rest with Microsoft-managed or customer-managed keys
- [ ] **Firewall rules:** verify storage account firewall restricts access to known networks
- [ ] **Soft delete:** verify soft delete enabled for blob storage

### 3. Virtual Machines

- [ ] **NSG rules:** `grep -rn "0\.0\.0\.0/0\|Internet\|source_address_prefix" --include="*.tf"` — check for overly permissive NSG rules
- [ ] **Disk encryption:** verify Azure Disk Encryption enabled
- [ ] **Boot diagnostics:** verify enabled for troubleshooting
- [ ] **Patch management:** verify automatic VM guest patching enabled
- [ ] **Just-in-time access:** verify JIT VM access configured for management ports

### 4. Azure SQL / Cosmos DB

- [ ] **Public network access:** `grep -rn "public_network_access_enabled.*true" --include="*.tf"` — HIGH: databases should use private endpoints
- [ ] **Firewall rules:** verify no `0.0.0.0` firewall rules allowing all Azure services
- [ ] **TLS version:** verify minimum TLS version 1.2
- [ ] **Auditing:** verify SQL auditing enabled
- [ ] **TDE:** verify Transparent Data Encryption enabled
- [ ] **AAD authentication:** verify Azure AD authentication used instead of SQL auth

### 5. AKS (Kubernetes Service)

- [ ] **Private cluster:** verify `private_cluster_enabled = true`
- [ ] **Network policy:** verify network policy enabled (Azure or Calico)
- [ ] **Azure AD integration:** verify AKS integrated with Azure AD for RBAC
- [ ] **RBAC enabled:** verify `role_based_access_control_enabled = true`
- [ ] **Azure Defender:** verify Defender for Containers enabled
- [ ] **Node auto-upgrade:** verify auto-upgrade channel configured

### 6. Azure Functions / App Service

- [ ] **HTTPS only:** verify `https_only = true`
- [ ] **FTPS state:** verify `ftps_state = "Disabled"` or `"FtpsOnly"`
- [ ] **Minimum TLS version:** verify `min_tls_version = "1.2"`
- [ ] **Authentication:** verify App Service Authentication/Authorization configured
- [ ] **CORS:** verify CORS restricted to known origins

### 7. Key Vault

- [ ] **Access policies:** verify access policies follow least privilege
- [ ] **Purge protection:** verify `purge_protection_enabled = true`
- [ ] **Soft delete:** verify `soft_delete_enabled = true`
- [ ] **Network ACLs:** verify Key Vault restricted to known networks
- [ ] **Secret rotation:** verify secret rotation policies in place

### 8. Networking (VNet, NSG, Firewall)

- [ ] **Default NSG rules:** verify no custom rules allowing all inbound from Internet
- [ ] **VNet peering:** verify peered VNets have appropriate security controls
- [ ] **Azure Firewall / WAF:** verify WAF enabled for public-facing applications
- [ ] **DDoS Protection:** verify DDoS protection enabled for production VNets
- [ ] **Private endpoints:** verify private endpoints used for PaaS services

### 9. Logging and Monitoring

- [ ] **Azure Monitor:** verify diagnostic settings enabled for all resources
- [ ] **Log Analytics:** verify logs sent to Log Analytics workspace
- [ ] **Azure Defender:** verify Defender enabled for applicable resource types
- [ ] **Activity Log:** verify Activity Log alerts for security events

**Search patterns:**
- `rg -n "0\.0\.0\.0/0\|allow_blob_public_access.*true\|public_network_access_enabled.*true\|Owner" --include="*.tf" --include="*.json" --include="*.bicep"`
- `rg -n "password\|secret\|client_secret\|connection_string" --include="*.tf" --include="*.json" --include="*.bicep"`

---

## Output Format

Same as AWS security scan output format, with provider = Azure.
