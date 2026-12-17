# Design Decisions

| Decision | Rationale |
|---|---|
| Validate before producing | Cheapest place to be wrong is before effort is spent. |
| Fewer, stronger books over volume | Volume optimizes the wrong objective and degrades quality. |
| Governance separate from pipeline | Rules change faster than stage mechanics. |
| One authoritative source per rule | Duplicated thresholds drift apart. |
| Scripts for mechanical work | Deterministic output, testable, cheaper than model calls. |
| Small-context stage loading | Keeps each stage focused and reduces inconsistency. |
| Three-valued gate outcomes | Separates "no" from "not enough evidence". |
| Persistent memory | Compounds knowledge; stops repeated research. |
| Retire rather than patch conflicting doctrines | A coherence audit found overlap; consolidation beat adding layers. |
| Stop adding governance past a point | Diminishing returns; throughput matters. |
| Human approval on irreversible steps | Responsible-AI boundary and accountability. |
| Independent per-market validation | Success in one market does not transfer automatically. |
