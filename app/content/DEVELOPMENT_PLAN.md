# HA Coacher development plan

## Product thesis

The app should become a persistent coaching relationship around Home Assistant, not a dashboard with motivational copy. The core loop is:

`notice → understand → choose → act → review → learn`

Home Assistant supplies durable runtime, identity, notifications, schedules, and conversation access. The app supplies the coaching formulation, memory, assessment, session state, and safety boundaries.

## Phase 1 — Reliable foundation

- Finish add-on build validation on every supported architecture.
- Add state migrations and atomic backups.
- Add explicit consent, privacy, export, and delete controls.
- Use Home Assistant notification services with quiet hours, retry/backoff, deduplication, and snooze.
- Add health sensors and services for due commitments, assessment freshness, and notification delivery.
- Add CI that builds the image and runs Python/API tests.

## Phase 2 — Coaching engine

- Add a structured formulation object: target, context, loop, hypothesis, evidence, confidence, leverage point, and review date.
- Add session state machine: contract, review, focus, explore, evoke, teach, plan, close, alliance check.
- Add a question-selection policy based on missing information and the current mode.
- Add a commitment evaluator that diagnoses misses rather than simply marking failure.
- Add client-rated alliance, usefulness, autonomy, challenge, and confidence measures.
- Add a coach self-audit log before every assistant response.

## Phase 3 — Memory and personalization

- Store only consented facts with source, timestamp, confidence, sensitivity, and expiry/review date.
- Retrieve a small relevant context window rather than dumping the entire history into prompts.
- Separate stable preferences, current goals, hypotheses, commitments, and private raw notes.
- Support correction, deletion, and “do not remember this” per item.
- Use the assessment to select the next question, not to produce a personality label.

## Phase 4 — Financial capability

- Add an Israeli cash-flow model with monthly and irregular costs, income timing, priority obligations, and debt inventory.
- Add safe-to-spend and runway calculations with visible assumptions.
- Add source/date/jurisdiction fields to every legal, tax, benefit, or investment claim.
- Add referrals and escalation pathways without embedding unverified provider recommendations.
- Add trend views for financial well-being, buffer, obligations current, and client-perceived control.

## Phase 5 — Conversation and voice

- Provide a Home Assistant conversation agent prompt that loads the persona contract and current consented context.
- Add conversation IDs and session continuity without pretending to remember what was not stored.
- Offer optional voice interaction through Home Assistant, with transcript visibility and a mute/stop control.
- Keep notifications short; put sensitive or complex content behind authenticated Ingress.

## Phase 6 — Evaluation and supervision

- Build a test set of coaching situations: ambivalence, avoidance, missed commitments, financial panic, overconfidence, crisis language, and requests for regulated advice.
- Score responses for understanding, autonomy, reflection quality, formulation accuracy, calibration, action specificity, safety, privacy, and appropriate referral.
- Add red-team tests for coercive reminders, false certainty, dependency, hallucinated financial rules, and unsafe mental-health responses.
- Review anonymized failure cases manually before changing prompts or policies.

## First milestone after this preview

Implement Phase 1’s state migration, reminder reliability, and HA sensors/services before adding more visual polish. The app must first be dependable, private, and interruptible; intelligence should be layered on top of that foundation.

## Ongoing learning backlog

- Load `BEHAVIOR_HOOKS.md` in the runtime and expose hook outcomes in the self-audit log.
- Add a research-log entry and regression tests whenever a coaching rule changes.
- Add explicit anti-sycophancy, anti-dependency, and coach-correction evaluation cases.
- Review the persona against new coaching, behavior-change, financial-coaching, and AI-safety evidence before each major release.

