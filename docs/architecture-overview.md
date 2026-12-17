# Architecture Overview

## Layers

```mermaid
flowchart TB
    subgraph Control
      OWN[Owner approvals]
      ORC[Orchestrator: stage-to-capability routing]
    end
    subgraph Pipeline
      A[Market validation] --> B[Research] --> C[Manuscript] --> D[QA] --> E[Cover + metadata] --> F[Format production] --> G[Publishing readiness] --> H[Marketplace / translation validation]
    end
    subgraph Knowledge
      SK[Skill modules]
      TP[Templates]
      MM[(Market memory)]
      RB[(Research bank)]
    end
    subgraph CrossCutting
      SEC[Security policy]
      AUD[Audit trail]
      ST[State files]
      GT[Quality gates]
      FH[Failure handling]
    end
    OWN --> ORC --> Pipeline
    Pipeline <--> Knowledge
    CrossCutting -.-> Pipeline
```

## Components

**Orchestrator.** A routing table maps each pipeline stage to the capability modules and output artifacts it needs. It limits how much is loaded at once, so each stage works from a small, relevant context rather than the whole system.

**Pipeline stages.** 21 active stages, from opportunity validation through publishing preparation, translation, and marketing. Each stage has defined inputs, outputs, and exit criteria.

**Skill modules.** 147 narrowly scoped capability modules in 13 categories (research, positioning, outlining, writing, covers, formatting, QA, translation, and others). Skills are composable and loaded on demand.

**Governance layer.** 33 system files define the rules the pipeline must obey: commercial gating, differentiation, catalog uniqueness, prose quality, distribution compliance, and tool security. Governance is separate from the pipeline so rules can change without rewriting stages.

**State.** Each book carries a state file (current stage, next action, blockers). A global state file and queue let any session resume deterministically.

**Market memory.** Every opportunity evaluated gets one persistent record with a disposition and structured re-check conditions. It is consulted before new research begins.

**Scripts.** Deterministic tooling handles what should not be left to a language model: PDF/EPUB assembly, cover compositing, completeness checks, and data analysis.

## Principles

1. Judgment-heavy work is done by models; mechanical work is done by scripts.
2. Rules live in one authoritative place and are referenced, never copied.
3. Every handoff between stages is a written artifact.
4. Nothing irreversible happens without a person.
