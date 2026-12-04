#!/usr/bin/env python3
"""Optional: validate the OSCAL SSP against NIST's published JSON schema.

Setup (third-party packages, run once):
    pip install jsonschema regex
    curl -sLO https://github.com/usnistgov/OSCAL/releases/download/v1.1.2/oscal_ssp_schema.json
Usage:
    python3 scripts/validate_oscal_schema.py oscal_ssp_schema.json
"""
import json
import sys
from pathlib import Path

import jsonschema
import jsonschema._keywords as keywords
import regex  # the OSCAL schema uses Unicode property escapes that Python's built-in re rejects

keywords.re = regex

schema = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
doc = json.loads((Path(__file__).resolve().parent.parent / "oscal" / "ssp-excerpt.oscal.json").read_text(encoding="utf-8"))
errors = list(jsonschema.Draft7Validator(schema).iter_errors(doc))
if errors:
    for e in errors:
        print(list(e.path), e.message[:300])
    sys.exit(1)
print("OK: OSCAL SSP validates against the schema.")
