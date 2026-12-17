# Quality Assurance

QA is layered and distributed across the pipeline, not a single final check.

| Layer | Intent |
|---|---|
| Structural | Framework density and outline redundancy checks before drafting |
| Prose | Rules targeting repetitive, generic, or machine-sounding writing |
| Factual | Claims are verified against sources; unverifiable claims are not shipped |
| Originality | A standing agent screens titles, subtitles, mechanisms, and structure for similarity to competitors **and** to the system's own catalog; it has non-overridable fail authority at the final gate |
| Metadata | Search and conversion quality of listing text |
| Compliance | Channel-specific rules |
| Rendering | Output files validated before upload; no internal/production artifacts may appear in reader-facing files |
| Readiness | A scored dimension report and final checklist, with override logging |

## Principles

- A render succeeding is not the same as a file being acceptable.
- QA agents can hold authority that later stages cannot override.
- Every check writes a report, which gives auditability.
- Scores and thresholds are centralized; stages reference them rather than restating them.

Thresholds and checklists are proprietary and not published.
