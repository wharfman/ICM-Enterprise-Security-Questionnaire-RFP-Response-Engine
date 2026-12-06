# caiq-pilot: AIS Application & Interface Security - Evidence

Batch: `stages/01_intake/output/batches/caiq-pilot-ais.md` (13 questions). Approved answers: `_shared/approved-answers/` is empty, so none apply.

### AIS-01.1
- Match: PARTIAL
- Limits: The SDLC policy and standard exist and are published in the handbook, and controlled documents as a class are reviewed, approved by management and communicated annually. No passage in the body text ties the SDLC documents to that controlled-document process. No passage shows application security policies being "evaluated" as such.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/security-and-technology-policies/software-development-lifecycle-policy.md
- Section: Purpose
- URL: https://handbook.gitlab.com/handbook/security/security-and-technology-policies/software-development-lifecycle-policy/

> Secure software development is critical to developing and maintaining a safe and trusted application. This policy outlines the general components of GitLab's software development lifecycle.

#### E2
- File: policies/gitlab-handbook/security/security-and-technology-policies/software-development-lifecycle-policy.md
- Section: Roles and responsibilities
- URL: https://handbook.gitlab.com/handbook/security/security-and-technology-policies/software-development-lifecycle-policy/

> | Security Governance | Responsible for creating and implementing this policy |

#### E3
- File: policies/gitlab-handbook/security/isms.md
- Section: Support
- URL: https://handbook.gitlab.com/handbook/security/isms/

> A formal [controlled document procedure](/handbook/security/controlled-document-procedure/) is in place to ensure that there is consistency in developing and maintaining controlled documents at GitLab utilizing a hierarchical approach. All controlled documents are available to all GitLab team members and the public through the [GitLab handbook](/) unless otherwise noted.

#### E4
- File: policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md
- Section: Audit Assurance: Compliance, Governance and Risk Management
- URL: https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/

> Controlled documents are reviewed, approved by management, and communicated to relevant employees annually.

### AIS-01.2
- Match: PARTIAL
- Limits: Annual review of controlled documents is shown; review "upon any significant changes" is not stated. As in AIS-01.1, no passage ties the SDLC documents to the controlled-document process.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/isms.md
- Section: Support
- URL: https://handbook.gitlab.com/handbook/security/isms/

> An annual review of controlled documents is required by the owner or assigned representative.

#### E2
- File: policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md
- Section: Audit Assurance: Compliance, Governance and Risk Management
- URL: https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/

> Controlled documents are reviewed, approved by management, and communicated to relevant employees annually.

### AIS-02.1
- Match: PARTIAL
- Limits: The documented baseline covers project and repository configuration (branch protection, review and approval, secret push protection, token access) for projects that influence the GitLab codebase, and baseline configuration of production servers. Application-level secure coding requirements are referenced as GitLab's secure coding guidelines on docs.gitlab.com, which is outside the snapshot. How the baseline is "maintained" is not stated.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/policies_and_standards/gitlab_projects_baseline_requirements.md
- Section: Purpose
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/gitlab_projects_baseline_requirements/

> The purpose of this page is to outline a minimum set of requirements that must be met by the projects defined in [Scope](#scope). The end goals are that no changes that ultimately impact the GitLab codebase can be made without independent review, and that the risk of vulnerabilities and supply chain attacks reaching production is reduced.

#### E2
- File: policies/gitlab-handbook/security/policies_and_standards/gitlab_projects_baseline_requirements.md
- Section: Scope
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/gitlab_projects_baseline_requirements/

> These baseline configurations must be applied to any project that influences the GitLab codebase directly or indirectly and/or that impacts the build, release or deployment of GitLab. This includes projects that contain production code, infrastructure, container builds, or CI/CD pipelines that deploy software contributing to GitLab the product.

#### E3
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Development and Testing
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Development must adhere to [Code review guidelines](/handbook/engineering/workflow/code-review/) and [secure coding best practices](https://docs.gitlab.com/ee/development/secure_coding_guidelines.html) (to avoid introducing vulnerabilities).

#### E4
- File: policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md
- Section: Application & Infrastructure Security
- URL: https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/

> Infrastructure management and configuration management tools are used for security hardening and to ensure baseline configuration standards have been established for production servers.

### AIS-03.1
- Match: PARTIAL
- Limits: One Application Security KPI (security review miss rate) is defined. The application security page says the team's operational metrics are being rebuilt and instrumentation is "still forthcoming". No passage ties metrics to business objectives or compliance obligations.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/metrics/key-performance-indicators.md
- Section: Merge Request Review Coverage Rate
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/metrics/key-performance-indicators/

> This KPI tracks our ability to review security-relevant merge requests that introduced a vulnerability, with or without prior security review. It is tracked through a security review miss rate that we target to get as close to 0% as possible, as that would mean that any merge request that was reviewed by the application security team did not end up introducing a vulnerability.

#### E2
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/_index.md
- Section: FY26 Metrics
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/

> Application Security is rebuilding our operational business health metrics in FY26. These metrics are in addition to Key Risk Indicators, project-level metrics, or sub-team specific metrics. For many of these, metrics instrumentation and reporting mechanisms are still forthcoming.

### AIS-04.1
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Purpose
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Secure software development is critical to developing and maintaining a safe and trusted application. This standard outlines the general components of GitLab's software development lifecycle.

#### E2
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Inception and Requirements
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Identified requirements are documented in the project management tool and made available for review and approval by relevant stakeholders.

#### E3
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Design
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Security: Developers must define how they will keep the application secure. This includes deciding how to protect user data and general application data.

#### E4
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Development and Testing
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Development work must undergo testing and approval prior to deployment to production. This includes configuration changes and other related changes that may not be considered "development" work.

#### E5
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Deployment
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Deployment of software at GitLab must adhere to all defined staging, testing, release, and rollback processes.

#### E6
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Maintenance
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> GitLab continuously monitors the state and stability of its platforms.

#### E7
- File: policies/gitlab-handbook/security/security-and-technology-policies/software-development-lifecycle-policy.md
- Section: Policy
- URL: https://handbook.gitlab.com/handbook/security/security-and-technology-policies/software-development-lifecycle-policy/

> Every merge request must be reviewed and approved by a reviewer who neither authored the change nor directed an agent to author it, and who exercises independent judgment in the review.

### AIS-05.1
- Match: PARTIAL
- Limits: Testing and approval are required before production, and GitLab.com packages pass blocking automated QA tests and a canary period before promotion. No passage sets out acceptance criteria for new information systems or upgrades, or ties them to compliance adherence or delivery goals. Application security reviews are explicitly non-blocking.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Development and Testing
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Development work must undergo testing and approval prior to deployment to production. This includes configuration changes and other related changes that may not be considered "development" work.

#### E2
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Deploying packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> After 30 minutes in the [canary stage of gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#production-canary), and provided no new exceptions or alerts are reported, the package is considered to be ready for deployment to [gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#production) and [staging.gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#staging)

#### E3
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/_index.md
- Section: Scope & Responsibilities
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/

> **SDX: Verify**: dynamic analysis testing, penetration testing, remediation of critical vulnerabilities, and [final security reviews](appsec-reviews.md) prior to release.

#### E4
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews.md
- Section: Is security approval required to progress?
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews/

> No, code changes do *not* require security approval to progress. Non-blocking reviews enables the freedom for our code to keep shipping fast, and it closer aligns with our values of iteration and efficiency. They operate more as guardrails instead of a gate.

### AIS-05.2
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Deploying packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> A set of automated QA end-to-end/integration tests are run. Note that two sets of blocking QA tests are executed, one targeting gstg-cny and the other targeting staging (gstg).

#### E2
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Building packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> New branches for deployment are created every hour from Monday through Friday. The branches are created
> from the latest commit that has passed the CI tests ('green build'). This means that if specs are
> failing in [`gitlab-org/gitlab`](https://gitlab.com/gitlab-org/gitlab), deployments cannot
> progress further.

#### E3
- File: policies/gitlab-handbook/security/product-security/vulnerability-management/_index.md
- Section: Vulnerability Management Standard
- URL: https://handbook.gitlab.com/handbook/security/product-security/vulnerability-management/

> Application (WebApp and container) vulnerability scanning must occur on a minimum of a monthly basis, and use scanners and scanner configuration tuned for the code being scanned. This includes enabling appropriate dependency scanning, container scanning, secrets scanning, and SAST scan jobs.

#### E4
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/application-security-automation-monitoring.md
- Section: Monitoring
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/application-security-automation-monitoring/

> GitLab's own [application security features](https://docs.gitlab.com/ee/user/application_security/) are running in CI

### AIS-06.1
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/policies_and_standards/software-development-lifecycle-standard.md
- Section: Deployment
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/software-development-lifecycle-standard/

> Deployment of software at GitLab must adhere to all defined staging, testing, release, and rollback processes.

#### E2
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: GitLab.com deployments process
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> Automated tasks in the [release-tools](https://gitlab.com/gitlab-org/release-tools) project are setup to build and deploy packages.

#### E3
- File: policies/gitlab-handbook/security/policies_and_standards/gitlab_projects_baseline_requirements.md
- Section: Scope
- URL: https://handbook.gitlab.com/handbook/security/policies_and_standards/gitlab_projects_baseline_requirements/

> These baseline configurations must be applied to any project that influences the GitLab codebase directly or indirectly and/or that impacts the build, release or deployment of GitLab. This includes projects that contain production code, infrastructure, container builds, or CI/CD pipelines that deploy software contributing to GitLab the product.

#### E4
- File: policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md
- Section: Application & Infrastructure Security
- URL: https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/

> An issue tracking system is in place to centrally maintain, manage, and monitor application and infrastructure changes from development through implementation.

### AIS-06.2
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Deploying packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> Every 15 minutes, an automated task selects the latest package that has completed building and starts the deployment process.

#### E2
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Deploying packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> After passing, the package is automatically deployed to gprd-cny, [the canary stage of gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#production-canary), where [covering the canary stage and how to use it](/handbook/engineering/infrastructure-platforms/environments/canary-stage) can take place.

#### E3
- File: policies/gitlab-handbook/engineering/deployments-and-releases/deployments/index.md
- Section: Deploying packages
- URL: https://handbook.gitlab.com/handbook/engineering/deployments-and-releases/deployments/

> The promotion to [gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#production) and [staging.gitlab.com](/handbook/engineering/infrastructure-platforms/environments/#staging) is triggered manually by the release
> managers.

### AIS-07.1
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/vulnerability-management.md
- Section: Purpose
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/vulnerability-management/

> This procedure applies to vulnerabilities identified in GitLab the product or its dependency projects and ensures implementation of the [Vulnerability Management Standard](../../vulnerability-management/).

#### E2
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/vulnerability-management.md
- Section: Fixing The Vulnerability
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/vulnerability-management/

> Vulnerabilities in the GitLab web application and all other products bundled with our Omnibus packages are fixed following the [patch release process](https://gitlab.com/gitlab-org/release/docs/blob/master/general/security/engineer.md). GitLab has two types of security releases: a regular monthly release, and a critical security release whenever a `~severity::1` issue is reported.

#### E3
- File: policies/gitlab-handbook/security/product-security/vulnerability-management/_index.md
- Section: Vulnerability Management Standard
- URL: https://handbook.gitlab.com/handbook/security/product-security/vulnerability-management/

> Vulnerabilities must be fixed within SLA timeframes, unless an exception exists. Where vulnerabilities are not fixed within SLA, the responsible group should work to understand which factors contributed to missing remediation SLA timeframes as part of regular group development retrospectives.

#### E4
- File: policies/gitlab-handbook/security/security-assurance/technical-and-organizational-measures.md
- Section: Threat and Vulnerability Management
- URL: https://handbook.gitlab.com/handbook/security/security-assurance/technical-and-organizational-measures/

> GitLab executes a 3rd party application penetration test on an annual basis, a process which includes additional 3rd party remediation testing if any high or moderate risk vulnerabilities are identified.

### AIS-07.2
- Match: DIRECT
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/product-security/vulnerability-management/_index.md
- Section: Approach & Strategy
- URL: https://handbook.gitlab.com/handbook/security/product-security/vulnerability-management/

> We do this by building tooling to gather, normalize and correlate various sources of data into actionable automated workflows which either directly address or mitigate findings. If this cannot be done automatically, we aim to make the output of this process easily available and understandable to the GitLab DRIs responsible for mitigating or fixing a finding.

#### E2
- File: policies/gitlab-handbook/security/product-security/vulnerability-management/automation.md
- Section: Issue Creation
- URL: https://handbook.gitlab.com/handbook/security/product-security/vulnerability-management/automation/

> For these groups, VulnMapper will automatically execute scans of relevant container images using GitLab, and after normalization and correlation of relevant advisory information, created tracking issues in GitLab correctly labelled for remediation.

#### E3
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/application-security-automation-monitoring.md
- Section: Monitoring
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/application-security-automation-monitoring/

> [Security Review Flow](/handbook/security/product-security/security-platforms-architecture/application-security/secure-code-review/security-review-flow/) is the GitLab Duo flow that reviews merge requests for security issues. It runs automatically on MRs in selected projects and is replacing the legacy Security MR Reviewer Flow below.

### AIS-08.1
- Match: PARTIAL
- Limits: Exposing or modifying an API endpoint is a listed trigger for an application security review, and GitLab.com applies rate limits at the controller and API endpoint level. Those reviews are non-blocking (see AIS-05.1 E4), and no API security standard or procedure (authentication, authorization, input validation for APIs) is in the snapshot.
- Approved answer: none

#### E1
- File: policies/gitlab-handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews.md
- Section: When to request a security review?
- URL: https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews/

> Exposing a new API endpoint, or modifying an existing one

#### E2
- File: policies/gitlab-handbook/engineering/infrastructure-platforms/rate-limiting/_index.md
- Section: Overview
- URL: https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/rate-limiting/

> Rate limiting is a critical feature in GitLab that enhances security and performance by restricting the number of requests users or IP addresses can make within a set timeframe. GitLab's approach to rate limiting helps prevent abuse, ensures fair resource allocation, and maintains system stability, effectively safeguarding against potential attacks and ensuring a reliable user experience.

#### E3
- File: policies/gitlab-handbook/engineering/infrastructure-platforms/rate-limiting/_index.md
- Section: ApplicationRateLimiter
- URL: https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/rate-limiting/

> `Gitlab::ApplicationRateLimiter` limits a single action, and is used when we need more flexibility than a request rate limit can provide, since it throttles at the controller, API, service, or worker level.

### AIS-08.2
- Match: NONE
- Approved answer: none
- Gap: [NEEDS HUMAN INPUT] No passage states that API security processes, procedures or technical measures are reviewed and updated at least annually or upon significant changes. Evidence that would answer it: an API security standard or procedure page that is a controlled document with an annual review, or a documented API security review cadence.

## Map additions

Pages used for this batch that are not in the AIS row of `_shared/frameworks/ccm-v4.1-domain-map.md` (paths relative to `_shared/policies/gitlab-handbook/`). A person decides whether to add them.

- security/policies_and_standards/gitlab_projects_baseline_requirements.md (AIS-02 baseline requirements, AIS-06 secure deployment)
- engineering/deployments-and-releases/deployments/index.md (AIS-05 testing, AIS-06 deployment automation)
- security/product-security/vulnerability-management/_index.md (AIS-05 scanning, AIS-07 remediation standard; also in the TVM row)
- security/product-security/vulnerability-management/automation.md (AIS-07.2 remediation automation; also in the TVM row's folder)
- engineering/infrastructure-platforms/rate-limiting/_index.md (AIS-08 API protection)

All five were added to the AIS row on 2026-12-05.
