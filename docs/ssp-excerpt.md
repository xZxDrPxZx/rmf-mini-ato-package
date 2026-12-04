# SSP Excerpt: NIST SP 800-53 Rev. 5 Controls for LFES

System: Lab File Exchange System (LFES), fictional, categorized Moderate-Moderate-Low (see `system-description.md`).
Source: the author's information assurance plan, *Information Assurance Plan for Mitigating Supply-Chain and Emerging Technology Risks Following the MOVEit Transfer Breach* (SNHU IT-549 coursework, Nov 2026). Control narrative derived from SNHU IT-549 coursework (Nov 2026).

## How to Read This Document

The source plan is written as organizational policy ("the organization shall..."). It does not describe a specific system, so these implementation statements describe the **intended** implementation of LFES under that policy. Nothing here claims a tool, setting, or result that the plan does not state.

Each control has:

* **Status:** one of
  * **Planned:** the plan states a requirement, but no implementation detail or evidence exists.
  * **Partial:** the plan states part of what the control requires; the rest is a gap (tracked in `artifacts/poam.csv`).
  * **Inherited:** the control is delivered by an enclave-level program outside the LFES boundary.
* **Source basis:** the section of the plan the statement comes from.
* **Not stated in the plan:** what the plan leaves out. These are the gaps.

## Summary

| Control | Title | Status | Main gap | POA&M |
| --- | --- | --- | --- | --- |
| AC-2 | Account Management | Partial | Account types, approval workflow, and automated account management are not specified | POAM-004, POAM-005 |
| AC-17 | Remote Access | **Planned (plan silent)** | Plan does not define remote access requirements; statement is derived from Zero Trust principles | POAM-006 |
| AU-2 | Event Logging | Partial | No list of auditable events | POAM-007 |
| AU-6 | Audit Record Review, Analysis, and Reporting | Partial (SOC inherited) | Review frequency and escalation thresholds not defined | POAM-008 |
| CM-6 | Configuration Settings | **Planned (plan silent)** | No configuration baseline or settings described | POAM-009 |
| IA-2 | Identification and Authentication (Organizational Users) | Planned | Plan states MFA for all users; no mechanism or product details | POAM-004 |
| IR-4 | Incident Handling | Inherited and Planned | No reporting timelines or severity thresholds | POAM-014 |
| RA-5 | Vulnerability Monitoring and Scanning | Partial | Scan tooling, scope, and remediation timelines not defined | POAM-012 |
| SI-2 | Flaw Remediation | Partial | No patch timelines beyond "rapid patching" | POAM-011 |
| CP-9 | System Backup | Partial | No RTO/RPO values; annual vs. semiannual testing conflict | POAM-010 |

---

## AC-2 Account Management

**Status:** Partial

**Implementation statement.** LFES access follows least privilege: each user receives only the minimum access needed for their assigned responsibilities, assigned through role-based access control (RBAC). Access permissions for LFES are reviewed quarterly. Privileges are removed promptly after employee separation, role change, or termination of a contractual relationship. Responsibility for access control and identity governance sits with the CISO, system administrators, and network engineers.

**Source basis:** *Access Control Protocols*; *Risk Matrix* (credential compromise and insider threat mitigations); *Maintenance and Continuous Improvement Plan* (quarterly access reviews); *Table 2*.

**Not stated in the plan:** account types (individual, group, service, guest); approval workflow for new accounts; who owns the quarterly review sign-off; a defined time limit for "promptly"; whether account disabling is automated (the plan only *recommends* automated access reviews as a future capability).

## AC-17 Remote Access

**Status:** Planned (plan silent on remote access specifics)

**Implementation statement.** The plan does not define remote access requirements. LFES is intended to be reachable remotely by approved users and partners only through the plan's Zero Trust principles: no trust based on network location, multifactor authentication for all users, device security validation, least-privilege access, and network segmentation. How remote sessions are established, monitored, and restricted is not specified and is marked planned.

**Source basis:** *Zero Trust Architecture* ("Trust shall never be assumed based solely on network location"); *Analysis of the Organizational Environment* (remote work capabilities noted as part of the environment).

**Not stated in the plan:** remote access methods; usage restrictions; authorization before connection; encryption of remote sessions; monitoring of remote sessions. This statement is **derived**, not stated.

## AU-2 Event Logging

**Status:** Partial

**Implementation statement.** LFES activity is logged and the logs are collected centrally. The plan requires centralized logging, a SIEM, and activity logging as an insider-threat mitigation, and continuous security monitoring. The specific event types LFES logs are not defined by the plan.

**Source basis:** *Incident Response Protocols* (centralized logging, SIEM); *Risk Matrix* (insider threat: activity logging); *Best Approaches* (centralized log collection).

**Not stated in the plan:** the list of auditable events; log content; log retention; which events are logged versus only reviewed after an incident.

## AU-6 Audit Record Review, Analysis, and Reporting

**Status:** Partial (SOC function inherited from the enclave)

**Implementation statement.** Security Operations Center (SOC) personnel provide continuous monitoring, identify security incidents, and investigate suspicious activity using centralized logging, SIEM, threat intelligence feeds, and continuous monitoring. The SOC function is provided at the enclave level, so LFES inherits it. The plan recommends behavioral analytics as an improvement but does not state it as implemented.

**Source basis:** *Security Leadership and Organizational Governance* (SOC role); *Incident Response Protocols*; *Best Approaches* (security monitoring).

**Not stated in the plan:** how often LFES records are reviewed; what findings trigger escalation; how results are reported and to whom (beyond "SOC escalates to the CISO" for suspected incidents).

## CM-6 Configuration Settings

**Status:** Planned (plan silent on configuration baselines)

**Implementation statement.** The plan assigns configuration management to system administrators and network engineers and refers to "secure configurations" for restoring systems after an incident, but it does not define a configuration baseline or specific settings. For LFES, a configuration baseline is therefore **planned** and not yet defined. The monthly scan SOP in this repo describes the intended process for comparing a system against an approved benchmark once one is selected.

**Source basis:** *Security Leadership and Organizational Governance* (system administrators: configuration management); *Incident Response Protocols* (recovery to "secure configurations"); *Zero Trust Architecture* (device security validation).

**Not stated in the plan:** baseline source; configuration settings; deviation approval; monitoring for unauthorized change.

## IA-2 Identification and Authentication (Organizational Users)

**Status:** Planned

**Implementation statement.** All LFES users authenticate with multifactor authentication (MFA). Identity is centralized, and the plan calls for OAuth 2.0 and OpenID Connect (OIDC) to provide token-based authorization and standardized authentication across cloud and hybrid environments, reducing credential sharing and password reuse. Identity is verified continuously rather than assumed from network location.

**Source basis:** *Access Control Protocols*; *Zero Trust Architecture* ("Multifactor authentication for all users", "Continuous identity verification"); *Identity Governance and Modern Information Assurance*.

**Not stated in the plan:** MFA mechanism or factor types; identity provider product; handling of service accounts; privileged-account authentication (privileged access management is only recommended as a future improvement). The plan treats identity governance as an existing *deficiency* to be fixed, so this is planned, not operating.

## IR-4 Incident Handling

**Status:** Inherited (enclave incident response program) and Planned (LFES-specific procedures)

**Implementation statement.** The organization maintains a formal incident response program aligned with NIST and CISA guidance, covering preparation, detection, analysis, containment, eradication, recovery, and lessons learned. Preparation includes awareness training, reporting procedures, current response documentation, and designated response personnel. Detection and analysis use centralized logging, SIEM, threat intelligence, and continuous monitoring. Containment isolates affected systems while preserving evidence for forensic investigation. Recovery restores systems from validated backups and secure configurations. After every significant incident, leadership conducts a lessons-learned review. For a suspected incident, personnel first notify the SOC, which escalates to the CISO, who coordinates with the CIO, Legal Counsel, and the Compliance Officer as required.

**Source basis:** *Incident Response Protocols*; *Conclusion* and *Table 2* (incident contacts).

**Not stated in the plan:** incident severity levels; reporting timelines to external parties; LFES-specific playbooks (the plan references the CISA playbooks only generally); incident response testing frequency.

## RA-5 Vulnerability Monitoring and Scanning

**Status:** Partial

**Implementation statement.** The plan lists vulnerability management activities among the existing security controls and requires quarterly vulnerability assessments. Findings from audits, penetration tests, and assessments feed policy and control improvements. The plan also names patch management and vulnerability management as system administrator responsibilities. Scan tools, scope, and credentials are not specified by the plan.

**Source basis:** *Analysis of the Organizational Environment* (current controls); *Maintenance and Continuous Improvement Plan* (quarterly vulnerability assessments; findings feed improvement); *Security Leadership* (system administrators).

**Not stated in the plan:** scanning tools; scan scope and frequency beyond "quarterly"; authenticated vs. unauthenticated scanning; remediation timelines by severity; how third-party software vulnerabilities (the MOVEit-type risk) are tracked beyond a recommended software inventory.

## SI-2 Flaw Remediation

**Status:** Partial

**Implementation statement.** LFES software and hosts are patched as part of patch management, with "rapid patching" listed as a mitigation for the software supply-chain compromise threat. System administrators and network engineers are responsible for patching. A software inventory is called for to support tracking of vendor software, including the file-transfer product itself.

**Source basis:** *Risk Matrix* (supply-chain: software inventory, rapid patching; ransomware: patch management); *Security Leadership* (patching).

**Not stated in the plan:** patch timelines by severity; testing before deployment; how vendor advisories are received and acted on; handling of unsupported or end-of-life software.

## CP-9 System Backup

**Status:** Partial

**Implementation statement.** Critical systems and data are backed up daily, with copies kept in geographically separate locations. The risk matrix also calls for offline backups as a ransomware mitigation. Recovery restores systems from validated backups. Recovery procedures are validated by testing: the plan states annual testing of recovery procedures and backup effectiveness. The backup location is outside the LFES boundary and is treated as inherited from the enclave.

**Source basis:** *Disaster Recovery Protocols*; *Risk Matrix* (ransomware and service disruption mitigations); *Maintenance and Continuous Improvement Plan*.

**Not stated in the plan:** RTO and RPO **values** (the plan says they "shall be established" but gives none); backup protection (encryption, access); retention; whether LFES is a "mission-essential service" subject to RTO/RPO. **Inconsistency in the plan:** *Disaster Recovery Protocols* says annual testing, while *Maintenance and Continuous Improvement Plan* lists semiannual disaster recovery exercises. This package does not resolve it (POA&M `POAM-010`).
