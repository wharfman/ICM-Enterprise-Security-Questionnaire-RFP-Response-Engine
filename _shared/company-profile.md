# Company Profile

## Company
GitLab Inc.

## Products in Scope
GitLab.com (GitLab's multi-tenant SaaS offering). Evidence that applies only to GitLab Dedicated or self-managed GitLab does not answer a question. Evidence that covers GitLab.com together with other offerings (for example "GitLab.com and GitLab Dedicated", or company-wide policies) does.

## Certifications
The handbook snapshot does not list GitLab.com's current certifications or report dates. Its certifications page refers readers to the GitLab Trust Center (https://trust.gitlab.com/), which is outside the snapshot. What the snapshot does state:

- PCI DSS: GitLab is in scope as a service provider (SAQ D) covering GitLab.com and a merchant (SAQ A). Source: policies/gitlab-handbook/security/security-assurance/security-compliance/pci-charter.md
- SOC 2 and ISO 27001 are named only as examples of audits the Security Compliance team supports, not as held certifications. Source: policies/gitlab-handbook/security/security-assurance/security-compliance/certifications.md

This section is context, not evidence: an answer claiming a certification needs a quoted policy passage or an approved answer. Certification names and report dates from the Trust Center: [NEEDS HUMAN INPUT].

## Hosting and Regions
- GitLab.com core infrastructure is primarily hosted in Google Cloud Platform's (GCP) `us-east1` region, across availability zones `us-east1-b`, `us-east1-c` and `us-east1-d`. Source: policies/gitlab-handbook/engineering/infrastructure-platforms/production/architecture/_index.md
- All GitLab.com backups are stored in multi-region object storage. Source: policies/gitlab-handbook/engineering/gitlab-com/policies/disaster-recovery/_index.md
- GitLab Dedicated, including Dedicated for Government on AWS GovCloud, is out of scope (see Products in Scope).
