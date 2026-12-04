# SOP: Monthly STIG Scan and POA&M Update

| Field | Value |
| --- | --- |
| Document type | Standard operating procedure (generic template) |
| Applies to | LFES (fictional) or any system the author owns and is authorized to scan |
| Owner | System owner / ISSO |
| Companion repo | [stig-hardening-poam](https://github.com/xZxDrPxZx/stig-hardening-poam) *(link pending publication; it will not resolve until that repo is public)* |
| Related controls | RA-5, SI-2, CM-6, CA-5 (POA&M), CA-7 (continuous monitoring) |

> **Scope and honesty note.** This is a template procedure. No scan has been run for this package and no results are included. The source plan requires *quarterly* vulnerability assessments; a **monthly** cycle here is an author-chosen cadence that is stricter than the plan, and the ConMon plan labels it that way. Scanning is performed only on systems the author owns or has written authorization to assess.

## Purpose

Run a repeatable configuration and vulnerability scan against an approved benchmark each month, convert unresolved findings into POA&M items, and keep the POA&M current so risk decisions are made on accurate information.

## Roles

| Role | Duty |
| --- | --- |
| System owner | Approves remediation work and accepts or escalates risk |
| ISSO | Runs the procedure, maintains the POA&M, reports status |
| System administrator | Performs remediation |

## Inputs

* Approved benchmark profile for the system's operating system (for example, a DISA STIG profile; selected under POAM-009)
* Prior month's scan results and POA&M
* Current asset and software inventory (POAM-001)

## Procedure

1. **Prepare (first week of month).** Confirm scan authorization and scope. Confirm the benchmark version in use and note any update. Record the scan date.
2. **Scan.** Run the scan using the companion repo's `scripts/scan.sh` or the organization's approved scanner. Save raw output (not committed to public repos if it contains sensitive details) and note the tool and benchmark versions.
3. **Compare.** Compare to the prior month's results: new findings, closed findings, and findings unchanged.
4. **Triage new findings.** For each new finding record: finding ID, affected control (STIG ID / CCI mapped to NIST SP 800-53 control), severity category (CAT I, II, III), and affected component. Use the companion repo's `generate_poam.py` to build the rows where possible.
5. **Update the POA&M.**
   * Add a row for each unresolved finding with weakness description, related control, milestone, and a scheduled completion date set by severity under the system owner's policy.
   * Mark closed items with closure date and the evidence that closes them (re-scan result or change ticket).
   * For any item the system owner accepts rather than fixes, record the written justification and the approver. Acceptance of residual risk for a real system belongs to the Authorizing Official.
6. **Remediate.** System administrators fix findings in priority order and record change tickets.
7. **Re-scan to verify** closure of remediated items. Do not close an item on a ticket alone.
8. **Report.** Send the ISSO's short status note to the system owner: counts of new, closed, and open items by category, any overdue items, and any requested risk acceptances. Escalate overdue CAT I items immediately.
9. **Feed the SSP and risk register.** If a finding shows that an SSP statement is wrong or a risk rating is out of date, update `docs/ssp-excerpt.md` and `artifacts/risk-register.csv`.

## Evidence Produced Each Month

* Scan report (raw and summarized) with tool and benchmark versions
* Updated `artifacts/poam.csv` with change notes
* Status note to the system owner
* Change tickets and re-scan results supporting closures

## Records and Retention

Retention periods are not defined by the source plan and must be set by the system owner (see POAM-007 for the related logging gap).

## Review

Review this SOP at least annually, matching the plan's annual policy review, and whenever the benchmark or tooling changes.
