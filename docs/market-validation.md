# Market Validation and Hard-Gate Design

Production effort is expensive; validation is cheap. The system therefore puts evidence gates **before** work, and treats a content gap alone as insufficient reason to build.

```mermaid
flowchart LR
    F[Format eligibility] --> D[Demand evidence] --> C[Competition viability] --> P[Positioning gap] --> DEC{Production decision}
    DEC --> PASS[PASS]
    DEC --> HOLD[HOLD]
    DEC --> REJ[REJECT]
```

## Gate categories

- **Marketplace eligibility**: can the minimum product set actually be sold there?
- **Evidence sufficiency**: is there enough data to decide, or is this a data gap?
- **Demand validation**: is there observable buyer activity?
- **Competition viability**: is the market beatable rather than merely empty or merely crowded?
- **Production readiness** and **QA acceptance** at later stages

## Design properties

- **Three-valued outcomes.** PASS / HOLD / REJECT. HOLD means "insufficient evidence", which is different from "no".
- **Evidence over inference.** A decision may not rest on a stage that failed to execute. Infrastructure failure is recorded as a data gap, not a negative verdict.
- **Secondary signals cannot override primary evidence.** Directional third-party data adds confidence but never rescues a weak primary signal.
- **Per-market independence.** Success in one market or language does not validate another.
- **Prospective application.** New gates apply to new work and are not retroactively applied to finished projects.

Exact thresholds, formulas, and scoring bands are proprietary and omitted. A synthetic walkthrough is in [`examples/synthetic-market-validation.md`](../examples/synthetic-market-validation.md).

## Market memory

Each evaluated opportunity becomes a persistent record. Illustrative schema (synthetic):

```json
{
  "market": "example-marketplace",
  "language": "example-language",
  "decision": "PASS | HOLD | REJECT",
  "evidence_summary": "...",
  "recheck_condition": "..."
}
```

```mermaid
flowchart LR
    NEW[New idea] --> CHK{In memory?}
    CHK -- yes, still valid --> USE[Reuse prior decision]
    CHK -- no / re-check condition met --> EVAL[Evaluate] --> REC[(Write record)] --> CHK
```

The real memory contents are private.
