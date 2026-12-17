# Workflow Overview

| Phase | Purpose |
|---|---|
| 1. Opportunity validation | Commercial viability is evaluated before production begins. |
| 2. Research | Structured research is collected and normalized into reusable records. |
| 3. Manuscript development | Content is developed in small, controlled units with continuity tracking, not whole-book generation. |
| 4. QA | Editorial, structural, originality, and factual checks run before production. |
| 5. Production | Cover, metadata, and digital/print files are prepared. |
| 6. Marketplace validation | Additional markets and languages are evaluated independently. |
| 7. Memory | Outcomes are persisted so failed opportunities are not repeatedly researched. |

```mermaid
flowchart LR
    V[1 Validate] --> R[2 Research] --> M[3 Manuscript] --> Q[4 QA] --> P[5 Production] --> X[6 Marketplace validation] --> Y[(7 Memory)]
    Y -. informs .-> V
```

## Human-in-the-loop checkpoints

```mermaid
flowchart TD
    S[System produces recommendation + evidence] --> H{Owner decision}
    H -- approve --> N[Next stage]
    H -- revise --> S
    H -- reject --> MEM[(Recorded in memory)]
```

Decisions that remain human-controlled:

- Starting production on a new book
- Approving publication
- Translating or localizing into a new language
- Publishing to any marketplace
- Changing the security scope of tools
- Major strategic decisions

Automated completion of a step is never treated as approval of it. Final judgment on quality, positioning, and visual taste is human.
