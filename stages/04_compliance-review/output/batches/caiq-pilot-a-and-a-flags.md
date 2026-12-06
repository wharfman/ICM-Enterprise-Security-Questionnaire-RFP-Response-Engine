# caiq-pilot: A&A review flags

Check mode, from `caiq-pilot-a-and-a-draft-answers.md` against `caiq-pilot-a-and-a-evidence.md`. 6 of 8 answers flagged (security 6, legal 0).

### A&A-02.1
- Domain: A&A
- Reviewer: security
- Reasons: PARTIAL, evidence mismatch
- Note: The evidence's Limits line says the snapshot names external audits but states an annual frequency only for penetration tests, not for the audits themselves. The Answer is still Yes to "at least annually".
- Question: Are independent audit and assurance assessments conducted according to relevant standards at least annually?
- Draft: Answer: Yes. Description: GitLab Cloud Services, including GitLab.com, are covered by a SOC 2 Type 2 report (Security & Confidentiality), and GitLab's ISMS includes external audits. GitLab conducts external, independent penetration tests of its production architecture at least annually.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md, "Technical and Organizational Security Measures for GitLab Cloud Services", https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/): "GitLab Cloud Services (including GitLab.com and GitLab Dedicated) meet the specific requirements of data protection, including, without limitation, Article 28 of the General Data Protection Regulation and which are listed as SOC 2 Type 2 (Security & Confidentiality)."
  - E2 (policies/gitlab-handbook/security/isms.md, "Performance", https://handbook.gitlab.com/handbook/security/isms/): "External audits (SOC 2 Type 2, TISAX, customer security assessments)"
  - E3 (policies/gitlab-handbook/security/security-assurance/field-security/independent_security_assurance.md, "SaaS", https://handbook.gitlab.com/handbook/security/security-assurance/field-security/independent_security_assurance/): "GitLab conducts external, independent penetration tests of our production architecture at least annually."
- Decision:
- Edited answer:

### A&A-03.1
- Domain: A&A
- Reviewer: security
- Reasons: PARTIAL, evidence mismatch
- Note: The evidence's Limits line says the risk-based testing is done by GitLab's own Security Compliance team; the snapshot does not say the external, independent assessments follow a risk-based plan. The Answer is still Yes to a question about independent assessments.
- Question: Are independent audit and assurance assessments performed according to risk-based plans and policies, and in response to significant changes or emerging risks?
- Draft: Answer: Yes. Description: GitLab's Security Compliance team performs risk-based control testing driven by GitLab's quarterly risk assessments. Controls are selected each quarter using risk criteria that include changes in people, process or technology. GitLab also performs annual security operational risk assessments of production applications and services, recorded in a risk register and prioritized by risk level.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/security-compliance/risk-based-control-testing.md, "What is Risk-based control testing?", https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/risk-based-control-testing/): "Risk-based control testing is proactive and focuses on mitigating the most significant risks to the organization, providing a more effective and resource-efficient means of maintaining security. It is adaptive, driven by indicators such as GitLab's quarterly risk assessments, and aims to continually improve security posture."
  - E2 (same file, "How are the controls selected for testing?"): "Changes in people, process or technology"
  - E3 (same file, "How are the controls selected for testing?"): "The team will coordinate quarterly to identify the controls to be tested for the next quarter based on the above criteria."
  - E4 (policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md, "Audit Assurance: Compliance, Governance and Risk Management", https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/): "GitLab performs annual security operational risk assessments of production applications and services. Results from risk assessment activities are documented in a risk register and prioritized for treatment based on risk level."
- Decision:
- Edited answer:

### A&A-04.1
- Domain: A&A
- Reviewer: security
- Reasons: evidence mismatch
- Note: Every sentence matches its quote, but the Answer is Yes to a question that also covers legal/contractual and statutory requirements applicable to the audit, and no quote shows those parts.
- Question: Is compliance verified regarding all relevant standards, regulations, legal/contractual, and statutory requirements applicable to the audit?
- Draft: Answer: Yes. Description: GitLab continuously monitors its security controls, which are mapped to applicable regulatory requirements and to the certifications and frameworks GitLab has committed to. The Security Compliance team monitors changes to relevant laws, regulations, standards and guidelines, and prepares for external audits by gathering evidence and documentation to demonstrate compliance with standards such as SOC 2 and ISO 27001.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/security-compliance/_index.md, "Core Competencies", https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/): "Continuous Monitoring of GitLab's Security Controls which are mapped to applicable regulatory requirements and security certifications/frameworks we have committed to."
  - E2 (same file and section): "Monitoring drafts and changes to relevant laws, executive orders, directives, regulations, policies, standards, and guidelines."
  - E3 (policies/gitlab-handbook/security/security-assurance/security-compliance/certifications.md, "External Audits, Certifications, and Attestations", https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/certifications/): "**Preparation and Coordination**: The team prepares for external audits by gathering necessary evidence, documentation, and ensuring the organization is ready to demonstrate compliance with standards such as SOC 2, ISO 27001, or other industry-specific regulations."
- Decision:
- Edited answer:

### A&A-05.1
- Domain: A&A
- Reviewer: security
- Reasons: evidence mismatch
- Note: "tracks them until the gaps are closed before the next audit" is stronger than E2, which says the team "tracks the progress of these plans, and ensures that actions are taken to close gaps before the next audit" (it does not say gaps are always closed). Also, no cited quote covers audit planning, report generation, review of past reports, or alignment with auditing standards, though the Answer is Yes and Status DRAFTED.
- Question: Is an audit management process defined and implemented to support audit planning, risk analysis, security control assessments, conclusions, remediation schedules, report generation, and reviews of past reports and supporting evidence and aligned with relevant auditing standards?
- Draft: Answer: Yes. Description: GitLab's Security Compliance team is the primary point of contact between auditors and the company and facilitates audit activities such as walkthroughs and interviews. Control testing assesses design and operating effectiveness and is managed through a defined control lifecycle in GitLab's governance, risk and compliance (GRC) application. When audits identify findings, the team develops remediation plans and tracks them until the gaps are closed before the next audit.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/security-compliance/certifications.md, "External Audits, Certifications, and Attestations", https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/certifications/): "**Liaison with Auditors**: The Security Compliance team acts as the primary point of contact between auditors and the company. We facilitate audit activities, such as walkthroughs and interviews, thereby minimizing disruption to operational teams and helping ensure that the audit is conducted smoothly."
  - E2 (same file and section): "**Remediation and Follow-up**: When findings or deficiencies are identified during audits, the team works to develop remediation plans, tracks the progress of these plans, and ensures that actions are taken to close gaps before the next audit."
  - E3 (policies/gitlab-handbook/security/security-assurance/security-compliance/security-control-lifecycle.md, "Purpose", https://handbook.gitlab.com/handbook/security/security-assurance/security-compliance/security-control-lifecycle/): "These lifecycle phases are managed in GitLab's governance, risk and compliance (GRC) application."
  - E4 (same file, "Testing"): "Assessing the Design and Operating Effectiveness of the control"
- Decision:
- Edited answer:

### A&A-06.1
- Domain: A&A
- Reviewer: security
- Reasons: evidence mismatch
- Note: The draft drops E1's scope: the program covers findings, exceptions or deficiencies "for any Tier 3 information system risks"; the draft presents it as covering findings generally.
- Question: Is a risk-based corrective action plan to remediate audit findings established, documented, approved, communicated, applied, evaluated, and maintained?
- Draft: Answer: Yes. Description: GitLab's Observation Management Program identifies, tracks, remediates and risk-rates findings, exceptions and deficiencies, including those from external audit activities. Remediation SLAs are set by each observation's risk rating, and testing results are reviewed by management together with remediation plans.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/observation-management-procedure.md, "Purpose", https://handbook.gitlab.com/handbook/security/security-assurance/observation-management-procedure/): "The Observation Management Program at GitLab is used to identify, track, remediate and provide a risk ratings of identified findings, exceptions or deficiencies for any Tier 3 information system risks that are identified as an output of compliance operations or other mechanisms by team members, such as self-identification of a system specific risk."
  - E2 (same file, "Identifying Observations"): "External audit activities"
  - E3 (same file, "Remediation SLA"): "Observation remediation SLA's are determined by the risk rating of the individual observation."
  - E4 (policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md, "Audit Assurance: Compliance, Governance and Risk Management", https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/): "The testing results are documented and reviewed by management, including remediation plans for identified observations."
- Decision:
- Edited answer:

### A&A-06.2
- Domain: A&A
- Reviewer: security
- Reasons: evidence mismatch
- Note: "managers through executive leadership handle escalation and resourcing" names a role that E2 does not contain; the quote is only "Responsible for escalation as necessary and resource allocation for remediation activity." with no subject.
- Question: Is the remediation status of audit findings regularly reviewed and reported to relevant stakeholders?
- Draft: Answer: Yes. Description: A Finding Coordinator tracks the milestones, work progress and validation of each remediation, and managers through executive leadership handle escalation and resourcing. Testing results and remediation plans are reviewed by management, and GitLab's ISMS includes unified reporting to executive leadership and external stakeholders.
- Evidence:
  - E1 (policies/gitlab-handbook/security/security-assurance/observation-management-procedure.md, "Observation Remediation", https://handbook.gitlab.com/handbook/security/security-assurance/observation-management-procedure/): "It is the responsibility of the Finding Coordinator to track the milestones, work progress and validation of the remediation activity."
  - E2 (same file, "Roles and Responsibilities"): "Responsible for escalation as necessary and resource allocation for remediation activity."
  - E3 (policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md, "Audit Assurance: Compliance, Governance and Risk Management", https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/): "The testing results are documented and reviewed by management, including remediation plans for identified observations."
  - E4 (policies/gitlab-handbook/security/isms.md, "Performance", https://handbook.gitlab.com/handbook/security/isms/): "Unified reporting to executive leadership and external stakeholders"
- Decision:
- Edited answer:
