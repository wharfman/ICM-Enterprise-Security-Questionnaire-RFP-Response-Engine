# CCM v4.1 Domain Map

Where to start looking in `_shared/policies/gitlab-handbook/` for each CAIQ v4.1 domain. Stage 02 loads only its own domain's row plus the Cross-Domain list. These are starting points, not limits: text-search `_shared/policies/` for anything the paths below miss, and propose the page for this map. A page may appear in more than one row; reading a page listed in another domain's row is fine (the one-batch rule is about batch files, not policy pages).

Paths are relative to `_shared/policies/gitlab-handbook/`. A path ending in `/` means the whole folder.

## Cross-Domain (check for every domain)

- security/security-assurance/technical-and-organizational-measures.md
- security/isms.md
- security/gitlab_security_resource_center.md
- security/security-assurance/security-compliance/certifications.md

## Domains

| Code | Batch slug | Domain | Start here |
|------|-----------|--------|------------|
| A&A | a-and-a | Audit & Assurance | security/security-assurance/security-compliance/; security/security-assurance/field-security/; security/security-assurance/observation-management-procedure.md |
| AIS | ais | Application & Interface Security | security/policies_and_standards/software-development-lifecycle-standard.md; security/security-and-technology-policies/software-development-lifecycle-policy.md; security/product-security/security-platforms-architecture/application-security/; security/policies_and_standards/gitlab_projects_baseline_requirements.md; engineering/deployments-and-releases/deployments/index.md; security/product-security/vulnerability-management/_index.md; security/product-security/vulnerability-management/automation.md; engineering/infrastructure-platforms/rate-limiting/_index.md |
| BCR | bcr | Business Continuity Mgmt & Operational Resilience | engineering/gitlab-com/policies/backup/; engineering/gitlab-com/policies/disaster-recovery/; engineering/infrastructure-platforms/production/architecture/disaster-recovery.md; security/information-system-contingency-plan-iscp.md; business-technology/entapps-documentation/policies/gitlab-business-continuity-plan.md |
| CCC | ccc | Change Control & Configuration Mgmt | security/security-and-technology-policies/change-management-policy.md; security/security-change-management-procedure.md; engineering/infrastructure-platforms/change-management/ |
| CEK | cek | Cryptography, Encryption & Key Mgmt | security/policies_and_standards/cryptographic-standard.md; security/product-security/vulnerability-management/encryption-policy.md; security/policies_and_standards/token-management-standard.md |
| DCS | dcs | Datacenter Security | security/policies_and_standards/physical-security-standard-for-company-assets.md; security/security-assurance/security-risk/third-party-risk-management.md (GitLab.com runs on cloud providers; physical controls are usually theirs) |
| DSP | dsp | Data Security & Privacy Lifecycle Mgmt | security/policies_and_standards/data-classification-standard.md; security/policies_and_standards/records-retention-deletion.md; legal/privacy/; legal/data-processing-agreement.md |
| GRC | grc | Governance, Risk & Compliance | security/security-assurance/governance/; security/security-assurance/security-risk/; security/security-assurance/observation-management-procedure.md; security/security-and-technology-policies/security-and-technology-policies-management.md; security/security-and-technology-policy-exception.md |
| HRS | hrs | Human Resources | security/security-assurance/governance/security-training.md; legal/acceptable-use-policy.md; people-policies/; people-group/offboarding/ |
| IAM | iam | Identity & Access Mgmt | security/security-and-technology-policies/access-management-policy.md; security/policies_and_standards/password-standard.md; security/security-assurance/security-compliance/access-reviews.md; security/corporate/systems/okta/ |
| IPY | ipy | Interoperability & Portability | legal/privacy/; legal/data-processing-agreement.md (product export features are in docs.gitlab.com, which is not in the snapshot: expect gaps) |
| I&S | i-and-s | Infrastructure Security | engineering/infrastructure-platforms/network-security.md; security/network-isolation.md; security/best-practices/google-cloud-security-best-practices.md; security/product-security/infrastructure-security/ |
| LOG | log | Logging & Monitoring | security/security-and-technology-policies/audit-logging-policy.md; security/policies_and_standards/security-logging-standard.md; security/security-operations/security-logging/; engineering/gitlab-com/policies/monitoring/ |
| SEF | sef | Security Incident Mgmt, E-Discovery & Cloud Forensics | security/security-operations/sirt/; engineering/incident-management.md; engineering/infrastructure-platforms/incident-management/ |
| STA | sta | Supply Chain Mgmt, Transparency & Accountability | security/security-assurance/security-risk/third-party-risk-management.md; security/product-security/supply-chain-risk-management/; legal/vendor-dpa.md |
| TVM | tvm | Threat & Vulnerability Mgmt | security/product-security/vulnerability-management/; security/security-and-technology-policies/penetration-testing-policy.md; security/product-security/psirt/; security/security-operations/threat-intelligence/ |
| UEM | uem | Universal Endpoint Mgmt | security/corporate/systems/sentinelone/; security/corporate/systems/macos/; security/corporate/systems/windows/; security/corporate/systems/linux/ |
