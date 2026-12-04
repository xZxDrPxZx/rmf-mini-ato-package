#!/usr/bin/env python3
"""Consistency checks for the RMF mini ATO package. Standard library only."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SSP_CONTROLS = ["AC-2", "AC-17", "AU-2", "AU-6", "CM-6", "IA-2", "IR-4", "RA-5", "SI-2", "CP-9"]
errors = []


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = []
        for n, row in enumerate(reader, start=2):
            if len(row) != len(header):
                errors.append(f"{path.name} line {n}: {len(row)} fields, expected {len(header)}")
                continue
            rows.append(dict(zip(header, row)))
    return header, rows


def split(v):
    return [x.strip() for x in v.split(";") if x.strip()]


_, risks = read_csv(ROOT / "artifacts" / "risk-register.csv")
_, poam = read_csv(ROOT / "artifacts" / "poam.csv")
risk_ids = {r["risk_id"] for r in risks}

for r in risks:
    if r["likelihood"] not in ("High", "Medium", "Low") or r["impact"] not in ("High", "Medium", "Low"):
        errors.append(f"{r['risk_id']}: likelihood/impact must be High, Medium, or Low")

for p in poam:
    if p["related_risk"] != "N/A" and p["related_risk"] not in risk_ids:
        errors.append(f"{p['poam_id']}: related_risk {p['related_risk']} not in risk register")
    for c in split(p["related_control"]):
        if c != "program-level" and c not in SSP_CONTROLS:
            errors.append(f"{p['poam_id']}: related_control {c} is not an SSP excerpt control")

covered = {c for p in poam for c in split(p["related_control"])}
for c in SSP_CONTROLS:
    if c not in covered:
        errors.append(f"{c}: no POA&M row references this control")

# SSP markdown and OSCAL must cover the same controls
ssp_md = (ROOT / "docs" / "ssp-excerpt.md").read_text(encoding="utf-8")
md_controls = set(re.findall(r"^## ([A-Z]{2}-\d+) ", ssp_md, flags=re.M))
if md_controls != set(SSP_CONTROLS):
    errors.append(f"ssp-excerpt.md controls {sorted(md_controls)} != expected {sorted(SSP_CONTROLS)}")

oscal = json.loads((ROOT / "oscal" / "ssp-excerpt.oscal.json").read_text(encoding="utf-8"))
ssp = oscal.get("system-security-plan", {})
for key in ("uuid", "metadata", "import-profile", "system-characteristics", "system-implementation", "control-implementation"):
    if key not in ssp:
        errors.append(f"OSCAL: missing system-security-plan.{key}")
oscal_ids = {r["control-id"].upper() for r in ssp.get("control-implementation", {}).get("implemented-requirements", [])}
if oscal_ids != set(SSP_CONTROLS):
    errors.append(f"OSCAL controls {sorted(oscal_ids)} != expected {sorted(SSP_CONTROLS)}")

if errors:
    print("FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(risks)} risks, {len(poam)} POA&M items, {len(SSP_CONTROLS)} SSP controls (markdown and OSCAL agree).")
