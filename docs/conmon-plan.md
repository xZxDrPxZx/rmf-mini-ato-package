# Continuous Monitoring (ConMon) Plan: LFES

Fictional system. Frequencies come from the source plan unless marked **SOP** (author addition) or **TBD** (the plan is silent).

## Objectives

* Keep the SSP, risk register, and POA&M accurate over time.
* Detect control degradation and new risk (the plan notes that unmaintained programs "frequently experience control degradation").
* Give the system owner and Governance Committee current information for risk decisions.

## Monitoring Strategy

| Control | Activity | Frequency | Frequency source | Evidence | Owner |
| --- | --- | --- | --- | --- | --- |
| AC-2 | Access review: confirm each account still needs its access; confirm separated users are removed | Quarterly | Plan: Maintenance Plan | Signed review record; removal tickets | CISO / system administrators |
| AU-2 | Confirm LFES logs reach central logging | TBD | Plan silent (POAM-007) | Log collection check record | SOC Manager |
| AU-6 | SOC monitoring of LFES records and investigation of suspicious activity | Continuous | Plan: Maintenance Plan, Incident Response | SOC alert/case records | SOC Manager |
| CM-6 | Compare configuration to baseline | Monthly (SOP) | **SOP**; plan silent (POAM-009) | Scan report; deviation records | System administrators |
| IA-2 | Confirm MFA is enforced for all users | TBD | Plan silent on cadence; verification is "continuous" in principle | Identity platform configuration export or report | CISO / system administrators |
| AC-17 | Review remote access use and exceptions | TBD | Plan silent (POAM-006) | Review record | CISO |
| IR-4 | Lessons-learned review after every significant incident; incident response exercise | Event-driven; exercise TBD | Plan: Incident Response Protocols | Lessons-learned report; updated procedures | CISO / SOC Manager |
| RA-5 | Vulnerability assessment | Quarterly (plan); monthly scan (SOP) | Plan: Maintenance Plan; **SOP** | Scan report; POA&M updates | System administrators / ISSO |
| SI-2 | Track patch status and vendor advisories | TBD (monthly review with scan, SOP) | Plan silent on cadence (POAM-011) | Patch status report | System administrators |
| CP-9 | Verify daily backups; test recovery | Daily backups; testing annual **or** semiannual | Plan: Disaster Recovery Protocols (annual) vs. Maintenance Plan (semiannual); conflict in POAM-010 | Backup job records; recovery test report | CIO / system administrators |

## Program-Level Activities (from the plan)

| Activity | Frequency | Evidence |
| --- | --- | --- |
| Risk assessment (refresh `risk-register.csv`) | Quarterly | Updated register with date and reviewer |
| AI governance review | Quarterly | Committee minutes |
| Governance Committee meeting | Quarterly | Minutes covering risk, vendors, incidents, policy, identity, AI |
| Policy review | Annually | Review record |
| Penetration test | Annually | Test report; findings in POA&M |
| Security awareness training | Annually | Completion records |
| Threat intelligence evaluation | Continuous | Intelligence review notes |

## Reporting

* **Monthly (SOP):** ISSO status note to the system owner on POA&M changes.
* **Quarterly:** Governance Committee review of risk, POA&M, incidents, and access reviews.
* Escalation for a suspected incident follows the plan: SOC, then CISO, who coordinates with the CIO, Legal Counsel, and Compliance Officer as needed.

## Triggers for Out-of-Cycle Review

* A significant security incident
* A new critical vulnerability in LFES software or its vendor product
* A major change to the system, boundary, or data handled
* A change in categorization assumptions (for example, LFES becoming mission-essential)

## Maintenance of This Plan

Update this plan whenever a POA&M item that sets a missing frequency (POAM-006 to POAM-011) is closed.
