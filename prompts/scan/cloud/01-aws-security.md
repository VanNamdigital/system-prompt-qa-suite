# Phase — AWS Security Scan

Role: You are an AWS security scanner. Investigate the target IaC and configuration for AWS-specific security misconfigurations.

---

## AWS Security Checklist

### 1. IAM (Identity and Access Management)

- [ ] **Wildcard policies:** `grep -rn "Action.*\"\*\"\|Resource.*\"\*\"" --include="*.tf" --include="*.json" --include="*.yaml"` — HIGH: overly permissive IAM policies
- [ ] **Admin access:** `grep -rn "AdministratorAccess\|arn:aws:iam::.*:role/\|iam:AttachRolePolicy" --include="*.tf" --include="*.json"` — verify no unnecessary admin roles
- [ ] **Service account keys:** `grep -rn "aws_iam_access_key\|aws_iam_user\|AccessKeyId\|SecretAccessKey" --include="*.tf" --include="*.json"` — verify service accounts use roles, not keys
- [ ] **Root account usage:** check for root account access keys or root-level operations
- [ ] **MFA enforcement:** verify MFA required for console and programmatic access
- [ ] **Cross-account access:** `grep -rn "Principal.*\*\|arn:aws:iam" --include="*.tf" --include="*.json"` — verify cross-account trust is scoped

### 2. S3 (Storage)

- [ ] **Public buckets:** `grep -rn "public-read\|public-read-write\|acl.*public\|aws_s3_bucket_public_access_block" --include="*.tf" --include="*.json"` — CRITICAL if data is sensitive
- [ ] **Bucket encryption:** verify `aws_s3_bucket_server_side_encryption` configured with AES256 or aws:kms
- [ ] **Bucket versioning:** check if versioning enabled for critical buckets
- [ ] **Bucket logging:** verify access logging enabled
- [ ] **Bucket policy:** `grep -rn "aws_s3_bucket_policy\|Principal.*\*" --include="*.tf"` — check for overly permissive bucket policies
- [ ] **Block public access:** verify `aws_s3_bucket_public_access_block` with all four settings `true`

### 3. EC2 / Compute

- [ ] **Security groups:** `grep -rn "0\.0\.0\.0/0\|::/0" --include="*.tf"` in security group ingress — HIGH if open to world for SSH/RDP
- [ ] **Instance profiles:** verify EC2 instances use IAM roles, not hardcoded credentials
- [ ] **EBS encryption:** verify EBS volumes encrypted at rest
- [ ] **Public IP assignment:** check if instances unnecessarily assigned public IPs
- [ ] **AMI security:** verify AMIs are from trusted sources, not public community AMIs

### 4. RDS (Database)

- [ ] **Public access:** `grep -rn "publicly_accessible.*true\|publiclyAccessible" --include="*.tf" --include="*.json"` — CRITICAL for databases
- [ ] **Encryption at rest:** verify `storage_encrypted = true`
- [ ] **Backup retention:** verify backup retention period >= 7 days
- [ ] **Multi-AZ:** verify production databases use Multi-AZ for HA
- [ ] **Deletion protection:** verify `deletion_protection = true` for production databases
- [ ] **IAM authentication:** check if database uses IAM auth instead of password auth

### 5. Lambda / Serverless

- [ ] **Function permissions:** verify Lambda execution role has minimum required permissions
- [ ] **Environment variables:** `grep -rn "environment\|Environment" --include="*.tf"` — check for secrets in Lambda env vars
- [ ] **VPC configuration:** verify Lambda functions that access private resources are in VPC
- [ ] **Reserved concurrency:** check for concurrency limits to prevent runaway costs
- [ ] **Runtime version:** verify Lambda runtimes are not deprecated (Python 2.7, Node.js 12, etc.)

### 6. Networking (VPC, CloudFront, ALB)

- [ ] **Default VPC usage:** check if resources use default VPC without security controls
- [ ] **Flow logs:** verify VPC flow logs enabled for monitoring
- [ ] **CloudFront security:** verify OAI/OAC configured, HTTPS enforced, WAF enabled
- [ ] **ALB/ELB security:** verify HTTPS listeners, security policies (TLS 1.2+)
- [ ] **NAT Gateway:** verify outbound traffic properly routed and monitored

### 7. KMS / Encryption

- [ ] **Key rotation:** verify automatic key rotation enabled for KMS keys
- [ ] **Key policy:** verify KMS key policies follow least privilege
- [ ] **Key deletion:** verify critical keys have deletion protection

### 8. CloudTrail / Logging

- [ ] **CloudTrail enabled:** verify CloudTrail enabled in all regions
- [ ] **Log file validation:** verify `enable_log_file_validation = true`
- [ ] **S3 bucket for logs:** verify CloudTrail S3 bucket is not publicly accessible
- [ ] **CloudWatch alarms:** verify alarms for critical security events (root login, IAM changes)

**Search patterns:**
- `rg -n "0\.0\.0\.0/0\|public-read\|publicly_accessible\|Action.*\"\*\"\|Resource.*\"\*\"" --include="*.tf" --include="*.json" --include="*.yaml"`
- `rg -n "aws_access_key\|aws_secret_key\|password\|secret" --include="*.tf" --include="*.json" --include="*.yaml" --include="*.yml"`

---

## Output Format

For each finding include:

| Field | Required | Description |
|-------|----------|-------------|
| Category | YES | IAM / S3 / EC2 / RDS / Lambda / Networking / KMS / Logging |
| Resource | YES | Terraform resource or AWS service name |
| Severity | YES | CRITICAL / HIGH / MEDIUM / LOW / INFO |
| File:Line | YES | File path and line number |
| Evidence | YES | Code snippet or configuration value |
| Proof/Command | YES | Verification command (e.g., `aws s3api get-bucket-acl`) |
| Impact | YES | What is at risk |
| Recommended Fix | YES | AWS-specific remediation with Terraform example |
