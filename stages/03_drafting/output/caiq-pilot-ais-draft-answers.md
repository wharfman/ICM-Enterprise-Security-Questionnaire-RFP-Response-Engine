# caiq-pilot: AIS Application & Interface Security - Draft Answers

Batch: `stages/01_intake/output/batches/caiq-pilot-ais.md` (13 questions). Evidence: `stages/02_evidence-lookup/output/caiq-pilot-ais-evidence.md`.

### AIS-01.1
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab maintains a Software Development Lifecycle policy that outlines the general components of its software development lifecycle, and Security Governance is responsible for creating and implementing it. Under a formal controlled document procedure, GitLab's controlled documents are available to all team members and the public through the GitLab handbook, and are reviewed, approved by management and communicated to relevant employees annually.
- Status: PARTIAL
- Citations: E1, E2, E3, E4

### AIS-01.2
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab requires an annual review of controlled documents by the owner or assigned representative, and controlled documents are reviewed, approved by management and communicated to relevant employees annually.
- Status: PARTIAL
- Citations: E1, E2

### AIS-02.1
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab documents a minimum set of baseline requirements that must be applied to any project that influences the GitLab codebase or impacts the build, release or deployment of GitLab, so that no changes impacting the codebase can be made without independent review. Development must adhere to code review guidelines and secure coding best practices, and configuration management tools are used to ensure baseline configuration standards have been established for production servers.
- Status: PARTIAL
- Citations: E1, E2, E3, E4

### AIS-03.1
- Answer: [NEEDS HUMAN INPUT]
- Ownership: CSP-owned
- Description: [NEEDS HUMAN INPUT] The evidence supports only part of this: GitLab Application Security defines a Merge Request Review Coverage Rate KPI, tracked through a security review miss rate targeted as close to 0% as possible. Application Security states it is rebuilding its operational business health metrics in FY26 and that, for many of these, instrumentation and reporting mechanisms are still forthcoming. No evidence ties metrics to business objectives or compliance obligations, so a reviewer must decide between Yes and No.
- Status: PARTIAL
- Citations: E1, E2

### AIS-04.1
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab maintains a Software Development Lifecycle standard covering inception and requirements, design, development and testing, deployment and maintenance. Requirements are documented for review and approval by relevant stakeholders; developers must define how they will keep the application secure, including how to protect user and application data; development work, including configuration changes, must undergo testing and approval before deployment to production; deployment must adhere to all defined staging, testing, release and rollback processes; and GitLab continuously monitors the state and stability of its platforms. Every merge request must be reviewed and approved by a reviewer who neither authored the change nor directed an agent to author it.
- Status: DRAFTED
- Citations: E1, E2, E3, E4, E5, E6, E7

### AIS-05.1
- Answer: Yes
- Ownership: CSP-owned
- Description: Development work, including configuration changes, must undergo testing and approval prior to deployment to production. A GitLab.com package is considered ready for deployment to GitLab.com after 30 minutes in the canary stage, provided no new exceptions or alerts are reported. GitLab Application Security's scope includes dynamic analysis testing, penetration testing, remediation of critical vulnerabilities and final security reviews prior to release; these security reviews are non-blocking and do not gate code changes.
- Status: PARTIAL
- Citations: E1, E2, E3, E4

### AIS-05.2
- Answer: Yes
- Ownership: CSP-owned
- Description: Deployment branches are created only from commits that have passed CI tests, and automated QA end-to-end and integration tests, including two sets of blocking QA tests, run during package deployment. Application vulnerability scanning, including dependency, container, secrets and SAST scanning, must occur at least monthly, and GitLab's own application security features run in CI.
- Status: DRAFTED
- Citations: E1, E2, E3, E4

### AIS-06.1
- Answer: Yes
- Ownership: CSP-owned
- Description: Deployment of software at GitLab must adhere to all defined staging, testing, release and rollback processes, and automated tasks in the release-tools project build and deploy packages. Baseline configurations must be applied to any project that impacts the build, release or deployment of GitLab, and an issue tracking system centrally maintains, manages and monitors application and infrastructure changes from development through implementation.
- Status: DRAFTED
- Citations: E1, E2, E3, E4

### AIS-06.2
- Answer: Yes
- Ownership: CSP-owned
- Description: Every 15 minutes an automated task selects the latest built package and starts the deployment process, and after passing, the package is automatically deployed to the canary stage of GitLab.com. Promotion to GitLab.com and staging.gitlab.com is triggered manually by the release managers.
- Status: DRAFTED
- Citations: E1, E2, E3

### AIS-07.1
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab's vulnerability management procedure applies to vulnerabilities identified in GitLab the product or its dependency projects. Vulnerabilities in the GitLab web application are fixed following the patch release process, with a regular monthly security release and a critical security release whenever a severity 1 issue is reported, and vulnerabilities must be fixed within SLA timeframes unless an exception exists. GitLab executes a third-party application penetration test annually, which includes third-party remediation testing if any high or moderate risk vulnerabilities are identified.
- Status: DRAFTED
- Citations: E1, E2, E3, E4

### AIS-07.2
- Answer: Yes
- Ownership: CSP-owned
- Description: GitLab builds tooling that gathers, normalizes and correlates data into automated workflows which directly address or mitigate findings, and where this cannot be done automatically, makes the output available to the responsible owners. VulnMapper automatically scans relevant container images and creates tracking issues labelled for remediation, and the GitLab Duo Security Review Flow runs automatically on merge requests in selected projects to review them for security issues.
- Status: DRAFTED
- Citations: E1, E2, E3

### AIS-08.1
- Answer: Yes
- Ownership: CSP-owned
- Description: Exposing a new API endpoint or modifying an existing one is a trigger for requesting an application security review. GitLab applies rate limiting to restrict the number of requests users or IP addresses can make within a set timeframe, including an application rate limiter that throttles at the controller, API, service or worker level.
- Status: PARTIAL
- Citations: E1, E2, E3

### AIS-08.2
- Answer: [NEEDS HUMAN INPUT]
- Ownership: Not Determined
- Description: [NEEDS HUMAN INPUT] The evidence file has no passage stating that API security processes, procedures or technical measures are reviewed and updated at least annually or upon significant changes (Match: NONE). An API security standard or procedure page that is a controlled document with an annual review, or a documented API security review cadence, would answer it.
- Status: [NEEDS HUMAN INPUT]
- Citations: none
