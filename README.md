# RMF Mini ATO Package: Fictional DoD-Style Lab System

**Target Role:** DoD Information System Security Officer (ISSO)  
**Requirement This Proves:** I can assemble the core documents of an authorization package (system description, categorization, SSP control statements, risk register, POA&M, SOP, and continuous monitoring plan) so that every statement traces back to a control and every open item traces back to a gap.  
**Core Competencies Demonstrated:** NIST Risk Management Framework (RMF) document flow, FIPS 199 / CNSSI 1253 categorization, NIST SP 800-53 Rev. 5 control implementation statements, qualitative risk register, POA&M construction, continuous monitoring planning, and honest gap marking (planned vs. partial vs. inherited).

---

## The Hook

A supply-chain breach like MOVEit shows that an organization can have solid internal controls and still lose data through a trusted vendor, so an ISSO has to turn that lesson into documents an authorizing official can actually review. This repo packages a fictional system description, an SSP excerpt for 10 NIST SP 800-53 Rev. 5 controls, a risk register, a POA&M, an SOP, and a ConMon plan, and a reviewer can replay the evidence by following the "Source basis" line under each control back to the section of the source plan it came from. The outcome is a small, reviewable ATO-style package that shows which controls the plan clearly supports, which it supports only in part, and which show up as open POA&M items.

> **Honesty note.** This is a documentation exercise on a **fictional lab system**. No real system was scanned, assessed, or authorized. There is no Security Assessment Report, no Authorizing Official decision, and no scan data in this repo. Where the source plan is silent on a control detail, the control is marked **Planned** or **Partial** and the gap goes into the POA&M instead of being filled in with invented implementation details.

*Control narrative derived from SNHU IT-549 coursework (Nov 2026).* The source plan lives in its own repo: [information-assurance-plan-moveit](https://github.com/xZxDrPxZx/information-assurance-plan-moveit).

---

## What I Built

A small, fictional ATO-style package for a DoD-style lab file-exchange system, organized by RMF step:

1. **System description and categorization** (`docs/system-description.md`): one page describing a fictional unclassified file-exchange system, with a FIPS 199 / CNSSI 1253 categorization of **Moderate (confidentiality) - Moderate (integrity) - Low (availability)** and the reasoning for each objective.
2. **SSP excerpt** (`docs/ssp-excerpt.md`): implementation statements for AC-2, AC-17, AU-2, AU-6, CM-6, IA-2, IR-4, RA-5, SI-2, and CP-9. Each control carries a status, a source basis (the section of the plan it comes from), and a list of what the plan does *not* say.
3. **Risk register** (`artifacts/risk-register.csv`): the plan's seven-threat risk matrix as CSV, kept qualitative (High / Medium only, no invented scores), with each threat mapped to candidate 800-53 controls.
4. **POA&M** (`artifacts/poam.csv`): open items for the gaps the plan itself flags (supply-chain visibility, vendor governance, AI oversight, identity governance) plus control details the plan leaves undefined. Completion dates are `TBD` because the plan gives none.
5. **SOP** (`docs/sop-monthly-stig-scan-poam-update.md`): a generic "Monthly STIG scan and POA&M update" procedure that links to the companion lab repo [stig-hardening-poam](https://github.com/xZxDrPxZx/stig-hardening-poam) *(link pending publication)*.
6. **Continuous monitoring plan** (`docs/conmon-plan.md`): one page listing which control gets which activity, how often, and what evidence, with the frequency source stated for every row.
7. **RMF diagram** (`diagrams/rmf-steps.md`): the seven RMF steps with where each document fits, and which steps this package does *not* cover.
8. **OSCAL SSP (stretch)** (`oscal/ssp-excerpt.oscal.json`): the same 10 controls as OSCAL v1.1.2 JSON.

---

## How to Review It

Suggested reading order, about 20 minutes:

1. `diagrams/rmf-steps.md` for the map of the package.
2. `docs/system-description.md` for the system and its categorization.
3. `docs/ssp-excerpt.md` for the 10 control statements. Read the "Not stated in the plan" line under each one; that is where the gaps are.
4. `artifacts/poam.csv` and confirm that each gap in the SSP has a POA&M row (`related_control` column) and a risk (`related_risk` column).
5. `docs/conmon-plan.md` and `docs/sop-monthly-stig-scan-poam-update.md` for how the package would be kept current.

## How to Run It

The only code is a small consistency check. It needs Python 3.9+ and no third-party packages (an optional OSCAL schema check is described below).

```bash
python3 scripts/validate_artifacts.py
```

It checks that:

* both CSVs parse and every row has every column,
* every `related_risk` in the POA&M exists in the risk register,
* every control in the SSP excerpt appears in the OSCAL JSON, and the OSCAL file has the required top-level SSP fields,
* every POA&M `related_control` is one of the 10 SSP controls or is marked `program-level`.

Optional OSCAL schema check, against NIST's published OSCAL v1.1.2 schema (needs two third-party packages):

```bash
pip install jsonschema regex
curl -sLO https://github.com/usnistgov/OSCAL/releases/download/v1.1.2/oscal_ssp_schema.json
python3 scripts/validate_oscal_schema.py oscal_ssp_schema.json
```

---

## Repository Contents

```
rmf-mini-ato-package/
├── README.md
├── diagrams/
│   └── rmf-steps.md
├── docs/
│   ├── system-description.md
│   ├── ssp-excerpt.md
│   ├── sop-monthly-stig-scan-poam-update.md
│   └── conmon-plan.md
├── artifacts/
│   ├── risk-register.csv
│   └── poam.csv
├── oscal/
│   └── ssp-excerpt.oscal.json
└── scripts/
    ├── validate_artifacts.py
    └── validate_oscal_schema.py
```

---

## What I'd Do Differently in Production

* **Replace the fictional system with a real boundary.** Categorization would come from the system owner and information owners using NIST SP 800-60 information types, not from an illustrative example.
* **Add the steps this package skips.** There is no Security Assessment Plan, Security Assessment Report, or authorization decision here. A real package would have an independent assessment and an Authorizing Official risk decision before any ATO.
* **Use an enterprise authorization and GRC tool.** In a real program, artifacts live in the organization's authorization-management system and are reviewed by the ISSM and Authorizing Official. That is future state for me, not experience I am claiming.
* **Back statements with evidence.** Every SSP statement would link to configuration exports, scan results, tickets, and signed records. Here the statements describe intended implementation from the plan only.
* **Replace qualitative ratings with the organization's risk method** and set real POA&M dates, owners, and resources.
* **Define the missing values** the plan leaves open (RTO/RPO values, patch timelines, auditable event list, configuration baseline).

## What I Learned

* An SSP statement is only as good as its source. Writing "Source basis" and "Not stated in the plan" under each control made it obvious which controls the plan truly covers and which it only implies.
* Gaps are a deliverable, not a failure. The POA&M is where honest "we don't have this yet" belongs, and it is what keeps the SSP credible.
* The source plan has an inconsistency I only caught by building the package: it calls for *annual* recovery testing in one section and *semiannual* disaster recovery exercises in another. Tracing CP-9 and the ConMon cadence forced that to the surface (see POA&M `POAM-010`).
* A framework like RMF is mostly about traceability: threat to risk to control to statement to POA&M to monitoring activity.

## Skills Demonstrated

* NIST RMF process and document flow (SP 800-37 Rev. 2 steps)
* FIPS 199 / CNSSI 1253 categorization reasoning
* NIST SP 800-53 Rev. 5 control writing and baseline awareness
* Qualitative risk register and POA&M construction
* Continuous monitoring planning
* Machine-readable compliance (OSCAL JSON)
* Documentation discipline: no invented metrics, evidence, or implementation claims
