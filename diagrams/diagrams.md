# Diagrams

## 1. System architecture

```mermaid
flowchart TD
    O[Owner] --> ORC[Orchestrator]
    ORC --> MV[Market Validation] --> R[Research] --> M[Manuscript] --> QA[Editorial / Factual QA] --> CM[Cover + Metadata] --> FP[Format Production] --> PR[Publishing Readiness] --> TV[Marketplace / Translation Validation] --> MM[(Market Memory)]
    SEC[Security] -.-> ORC
    AUD[Audit trail] -.-> ORC
    ST[State] -.-> ORC
    GT[Quality gates] -.-> ORC
    HA[Human approval] -.-> ORC
    BR[Browser research] -.-> R
    FH[Failure handling] -.-> ORC
```

## 2. End-to-end lifecycle

```mermaid
flowchart LR
    A[Idea] --> B[Validate] --> C[Research] --> D[Differentiate + position] --> E[Outline] --> F[Draft + refine] --> G[QA] --> H[Produce] --> I[Publish prep] --> J[Marketing / translation]
```

## 3. Commercial validation gate flow

```mermaid
flowchart TD
    S[Concept] --> G0{Format eligible?}
    G0 -- no --> REJ[REJECT]
    G0 -- yes --> G1{Evidence sufficient?}
    G1 -- no --> HOLD[HOLD: data gap]
    G1 -- yes --> G2{Demand + competition viable?}
    G2 -- no --> REJ
    G2 -- yes --> G3{Positioning gap?}
    G3 -- no --> REJ
    G3 -- yes --> OK[PASS: request owner approval]
```

## 4. Human-in-the-loop approvals

```mermaid
sequenceDiagram
    participant Sys as System
    participant Own as Owner
    Sys->>Own: Recommendation + evidence
    Own-->>Sys: Approve / revise / reject
    Sys->>Sys: Record decision in state + memory
    Note over Own: Required for: start production, publish, translate, scope changes
```

## 5. Market-memory feedback loop

```mermaid
flowchart LR
    I[Opportunity] --> C{Prior record?}
    C -- yes --> R[Reuse or re-check on condition]
    C -- no --> E[Evaluate]
    E --> W[(Write record)]
    W --> C
```
