# System Description: Lab File Exchange System (LFES)

> **Fictional system.** LFES does not exist. It is a DoD-style lab system invented to give the control statements something to attach to. All data described here is placeholder data. No real organization, unit, installation, or system is represented.

| Field | Value |
| --- | --- |
| System name / acronym | Lab File Exchange System (LFES) |
| System type | Minor application within a fictional lab enclave |
| Environment | Hybrid: on-premises servers plus cloud-hosted supporting services, matching the "interconnected technology environment" the source plan describes |
| Network | Unclassified |
| Information handled | Fictional controlled unclassified information (CUI) placeholder files exchanged between internal staff and external partners |
| Operating status | Hypothetical: proposed |
| Source plan | [information-assurance-plan-moveit](https://github.com/xZxDrPxZx/information-assurance-plan-moveit) (control narrative derived from SNHU IT-549 coursework, Nov 2026) |

## Purpose

LFES is a web-based managed file-transfer service. Internal users upload and download files, and approved external partners exchange files with them. The design deliberately resembles the kind of third-party file-transfer product at the center of the 2023 MOVEit Transfer breach, because that case is the basis of the source plan: a trusted vendor product that moves sensitive data is both useful and a supply-chain risk.

## Authorization Boundary

Inside the boundary:

* The file-transfer application and its host servers
* The system's local storage and its backup copies
* Logging output from the application and hosts

Outside the boundary (inherited or external, to be documented as such):

* The enclave identity provider and multifactor authentication service
* The enclave Security Operations Center (SOC) and its centralized logging / SIEM
* The geographically separate backup location
* The third-party vendor that supplies the file-transfer software

No interconnections are assumed. Any real external connection would require its own interface agreement; that is outside this exercise.

## Roles

The source plan names organizational roles. This table uses them as written and adds the RMF roles a DoD-style package would expect, marked as assumed.

| Role | Source | Responsibility in this package |
| --- | --- | --- |
| CISO | Source plan | Chairs the Information Assurance Governance Committee; primary incident contact |
| CIO | Source plan | Technology alignment, disaster recovery and continuity with system administrators |
| SOC Manager | Source plan | Incident response and monitoring |
| System administrators / network engineers | Source plan | Patching, configuration, segmentation, access control implementation |
| Compliance Officer / Data Protection Officer | Source plan | Regulatory and privacy compliance |
| Authorizing Official (AO) | Assumed (DoD-style) | Would make the risk-acceptance decision; **no decision is made in this repo** |
| ISSM / ISSO | Assumed (DoD-style) | The ISSO role is the portfolio target; the author wrote the package in that voice |

> The source plan uses commercial-style titles (CISO, CIO). A real DoD program would map responsibilities to its own roles. That mapping is not attempted here.

## Security Categorization (FIPS 199 / CNSSI 1253)

**Result: Confidentiality = Moderate, Integrity = Moderate, Availability = Low (Moderate-Moderate-Low).**
**Overall system impact (high-water mark): Moderate.**

This is an **illustrative** categorization for a fictional system. A real one would come from the system owner and information owners using NIST SP 800-60 information types.

| Objective | Impact | Rationale |
| --- | --- | --- |
| Confidentiality | **Moderate** | LFES exists to move sensitive files between organizations. The source plan's central lesson is that unauthorized disclosure through a trusted file-transfer product can have serious adverse effects, so a failure of confidentiality is the primary concern. |
| Integrity | **Moderate** | Modified files in transit or at rest could mislead recipients or corrupt downstream records. The source plan names integrity weaknesses (limited visibility into software behavior, undetected exploitation of trusted systems) as part of the breach lesson. |
| Availability | **Low** | LFES is designated as a non-mission-essential convenience service: a temporary outage delays transfers but does not stop a mission function. The source plan sets RTO/RPO for "mission-essential services", and LFES is assumed not to be one. |

**Judgment call to flag.** The source plan's risk matrix rates *service disruption from vendor or infrastructure failure* as High impact for the organization overall. Setting LFES availability to Low is therefore an assumption about this one system's role, not a statement from the plan. If LFES were designated mission-essential, availability would move to Moderate and CP-9 would need RTO/RPO values (see POA&M `POAM-010`).

## Control Selection Note

The ten controls in `ssp-excerpt.md` (AC-2, AC-17, AU-2, AU-6, CM-6, IA-2, IR-4, RA-5, SI-2, CP-9) are all part of the NIST SP 800-53 Rev. 5 Low and Moderate baselines, so they apply under a Moderate overall impact. They are a ten-control excerpt, not a full baseline. CNSSI 1253 selects baselines per security objective and then applies overlays; this exercise does not apply overlays or tailoring.

## Data Handling

* No real data of any kind is used or stored in this repository.
* Sample content for any demonstration would be fictional or public.
