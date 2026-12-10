import guidance from './walkthrough-guidance.json' with {type: 'json'};

export type WalkthroughGuidance = Record<string, {
  title: string;
  rule: string;
  /** Opt in to name redaction and the stricter feedback rules in walkthrough-feedback.mts. */
  safeguards?: boolean;
  /** Checkpoints that report what other people did or said; the name screen is strict there. */
  people_checkpoints?: string[];
  /** Fields that ask about other people: '*' for a whole checkpoint, or table row labels. Never sent to a provider. */
  withheld?: Record<string, string[]>;
  checkpoints: Record<string, string>;
}>;

/** Shared with the artifact validator; criteria never come from browser requests. */
export const WALKTHROUGH_GUIDANCE: WalkthroughGuidance = guidance;
