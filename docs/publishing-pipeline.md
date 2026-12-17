# Publishing Pipeline

A book moves through these functional stages. Each produces written artifacts consumed by the next.

| Stage group | Output (illustrative) |
|---|---|
| Intelligence and research | Validated opportunity, structured research records |
| Differentiation and positioning | Positioning decision, title/subtitle candidates screened for similarity |
| Outline | Chapter architecture and transformation arc |
| Manuscript and refinement | Chapters, continuity log, fact-check log |
| Front/back matter | Channel-appropriate matter |
| Production design | Cover, interior formatting, export specs |
| Metadata | Description, categories, keywords |
| QA and compliance | Risk reports and a readiness verdict |
| Rendering | EPUB and print-ready PDFs with validation reports |
| Publishing preparation | Final checklist |
| Marketing and organic traffic | Launch planning |
| Translation | Per-language production, only after per-market validation |

## Distribution awareness

The pipeline models multiple retail and print channels with different compliance rules (for example, back matter and print statements that must differ per channel). Differences are encoded as written doctrines and automated checks rather than memory.

## Deterministic tooling

Scripts assemble EPUB and print PDFs, composite covers from measured page counts, and verify translation completeness. Geometry derived from rendered output (for example, spine width) is treated as pending until rendering finishes, a rule added after a real defect (see [lessons learned](lessons-learned.md)).
