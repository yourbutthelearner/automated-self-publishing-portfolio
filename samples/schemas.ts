// SYNTHETIC / NON-PRODUCTION: illustrative interfaces only.
export type Decision = "PASS" | "HOLD" | "REJECT";

export interface GateResult {
  gate: string;            // e.g. "format-eligibility"
  decision: Decision;
  evidenceSummary: string;
  evidenceComplete: boolean; // false => decision must not be REJECT on missing data
}

export interface MemoryRecord {
  market: string;
  language: string;
  decision: Decision;
  evidenceSummary: string;
  recheckCondition?: string;
}

export interface StageState {
  stage: string;
  nextAction: string;
  blockers: string[];
  awaitingHumanApproval: boolean;
}

export interface StageAdapter {
  run(input: unknown): Promise<unknown>;  // mock adapters in tests
}
