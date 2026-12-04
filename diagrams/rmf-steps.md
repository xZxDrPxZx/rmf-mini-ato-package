# RMF Steps and Where Each Document Fits

The seven steps follow NIST SP 800-37 Rev. 2. Solid boxes are covered by this package. Dashed boxes are intentionally **not performed** because this is a fictional documentation exercise.

```mermaid
flowchart LR
    P["1. PREPARE<br/>Roles, risk context<br/>docs/system-description.md (roles)<br/>artifacts/risk-register.csv"]
    C["2. CATEGORIZE<br/>FIPS 199 / CNSSI 1253<br/>docs/system-description.md"]
    S["3. SELECT<br/>800-53 Rev. 5 controls<br/>docs/ssp-excerpt.md (control list)"]
    I["4. IMPLEMENT<br/>Implementation statements<br/>docs/ssp-excerpt.md<br/>oscal/ssp-excerpt.oscal.json<br/>docs/sop-monthly-stig-scan-poam-update.md"]
    A["5. ASSESS<br/>Not performed<br/>(no SAP / SAR)"]
    Z["6. AUTHORIZE<br/>Not performed<br/>(no AO decision)<br/>POA&M would accompany the package<br/>artifacts/poam.csv"]
    M["7. MONITOR<br/>docs/conmon-plan.md<br/>docs/sop-monthly-stig-scan-poam-update.md<br/>artifacts/poam.csv (updates)"]

    P --> C --> S --> I --> A --> Z --> M
    M -. "significant change or new risk" .-> C
    M -. "findings feed POA&M" .-> I

    classDef done fill:#e8f1ff,stroke:#2b5cab,color:#111;
    classDef skipped fill:#f5f5f5,stroke:#888,stroke-dasharray: 5 5,color:#555;
    class P,C,S,I,M done;
    class A,Z skipped;
```

## Document-to-Step Table

| RMF step | Document or artifact | Covered here? |
| --- | --- | --- |
| Prepare | `docs/system-description.md` (roles), `artifacts/risk-register.csv` | Yes, at a basic level |
| Categorize | `docs/system-description.md` | Yes |
| Select | `docs/ssp-excerpt.md` (10 controls) | Partially (10 controls only, not a full baseline) |
| Implement | `docs/ssp-excerpt.md`, `oscal/ssp-excerpt.oscal.json`, SOP | Yes, as intended implementation from the plan |
| Assess | None | No |
| Authorize | `artifacts/poam.csv` (would be submitted with the package) | No decision made |
| Monitor | `docs/conmon-plan.md`, SOP, POA&M updates | Yes, as a plan |

## Traceability Chain

```mermaid
flowchart LR
    T["Threat<br/>(risk-register.csv)"] --> K["Control<br/>(ssp-excerpt.md)"]
    K --> G["Gap<br/>('Not stated in the plan')"]
    G --> O["POA&M item<br/>(poam.csv)"]
    O --> N["Monitoring activity<br/>(conmon-plan.md)"]
```
