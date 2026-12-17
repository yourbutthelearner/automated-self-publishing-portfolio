# Automated Self-Publishing System — Portfolio

**An AI-assisted, human-governed system for producing nonfiction books for Amazon KDP and multi-market publishing workflows.**

> **Proprietary notice.** This repository is a sanitized portfolio representation of a larger private production system. Proprietary prompts, production algorithms, commercial research data, internal heuristics, and implementation-specific automation have intentionally been omitted. Their absence is deliberate; it is not evidence that the system does not exist.
>
> **Disclaimer.** Every example here is synthetic and labelled **SYNTHETIC / PORTFOLIO EXAMPLE**. No customer, publisher, or private data is included, and no commercial datasets are published. This repo exists to show architecture and engineering approach, not to be a runnable copy of the system.

## The problem

Traditional nonfiction publishing is a chain of disconnected manual stages: someone guesses a topic, researches it ad hoc, writes, edits, designs a cover, formats files, writes metadata, and only then learns whether the market wanted the book. Failures surface late, lessons are not retained, and every book restarts from zero.

## The system

I designed and directed the build of an integrated workflow that coordinates:

- **Commercial validation** before any production effort is spent
- **Research** collected and normalized into structured, reusable records
- **Manuscript development** through controlled, staged generation
- **Editorial and factual QA**
- **Cover, metadata, and format production** (EPUB and print)
- **Publishing readiness** checks
- **Per-marketplace and per-language validation** before any translation begins
- **Persistent market memory** so rejected opportunities are not re-researched

```mermaid
flowchart TD
    O[Owner] --> ORC[Orchestrator]
    ORC --> MV[Market Validation]
    MV --> R[Research]
    R --> M[Manuscript Development]
    M --> QA[Editorial and Factual QA]
    QA --> CM[Cover and Metadata]
    CM --> FP[Format Production]
    FP --> PR[Publishing Readiness]
    PR --> TV[Marketplace and Translation Validation]
    TV --> MM[(Market Memory)]
    MM -. feedback .-> MV
```

More diagrams: [`diagrams/`](diagrams/diagrams.md).

## Scale (verified from the private repository)

| Measure | Count |
|---|---|
| Active workflow pipeline stages | 21 (23 pipeline files; 2 superseded and retained for history) |
| Reusable skill modules | 147 across 13 functional categories |
| System governance / doctrine files | 33 (16 are named doctrines) |
| Reusable project templates | 110 across 14 template groups |
| Automation / build scripts (Python, JavaScript) | 15 |
| Book projects run through the system | 6, across 5 distinct author brands |
| Research-bank records | 93 files |
| Amazon marketplaces covered by research infrastructure | 17 domains |
| Markdown documents tracked | ~1,200 (~55,000 lines of pipeline, skill, and governance specification) |

## Engineering and product themes

- **Agent orchestration**: a stage-to-capability routing layer decides what context and skills load at each stage, under an explicit context budget.
- **Hard gates**: later stages cannot start until earlier evidence requirements are met. See [`docs/market-validation.md`](docs/market-validation.md).
- **State and memory**: per-book state files plus a cross-project market memory. See [`docs/architecture-overview.md`](docs/architecture-overview.md).
- **Research automation**: including constrained, transparent browser automation.
- **Quality assurance**: staged editorial, originality, compliance, and rendering checks. See [`docs/quality-assurance.md`](docs/quality-assurance.md).
- **Failure handling**: a root-cause methodology that turns each material failure into a system-level fix. See [`docs/lessons-learned.md`](docs/lessons-learned.md).
- **Human-in-the-loop**: irreversible decisions stay with a person. See [`docs/workflow-overview.md`](docs/workflow-overview.md).
- **Security**: default-deny tool policy and scoped browser access. See [`docs/security-and-safety.md`](docs/security-and-safety.md).

## What this demonstrates

- AI workflow architecture and agent orchestration
- Automation engineering and reusable pipeline design
- Research pipelines and browser automation
- Structured decision systems and acceptance gates
- State and memory systems
- Responsible-AI controls and auditability
- Publishing operations and product thinking
- Translating a business objective into a governed, multi-stage system

## Authorship

This is an AI-assisted system built through human-directed engineering and orchestration. My contribution is the system design, workflow engineering, gate and validation design, prompt/system architecture, product decisions, and production management. It is **not** a claim that every line was hand-coded, nor that publishing runs with zero human oversight; it deliberately does not.

## Repository map

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Architecture, workflow, validation, pipeline, QA, security, design decisions, lessons |
| [`examples/`](examples/) | Synthetic market-validation output and a synthetic example project |
| [`diagrams/`](diagrams/diagrams.md) | Mermaid diagrams |
| [`samples/`](samples/) | Simplified, non-production interfaces and a toy state machine with tests |
