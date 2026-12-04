# HA Coacher requirements and roadmap

## Delivered in 0.1.0

- Home Assistant app metadata and multi-architecture build configuration.
- Ingress web UI on port 8099.
- Persistent state in `/data/state.json`.
- Six-section coaching intake with financial context, behavior loops, coaching contract, WHO-5, and CFPB financial well-being items.
- WHO-5 and CFPB baseline scoring.
- Check-ins, commitments, session records, and assessment persistence.
- Home Assistant notification-service bridge for phone reminders.
- Home Assistant conversation API bridge with a local fallback prompt.
- Bundled evidence boundary and runtime coaching manual.

## Next engineering work

- Conversation memory that retrieves only consented, relevant facts.
- Structured coach formulation: hypotheses, evidence, confidence, and review dates.
- Session engine with explicit contracting, agenda, reflections, change talk, options, commitment, and review stages.
- Recurring reminders with timezone-aware quiet hours, retry/backoff, deduplication, snooze, and opt-out.
- HA sensors for financial well-being, active commitment, last session, and reminder health.
- HA services such as `ha_coacher.start_session`, `ha_coacher.create_commitment`, and `ha_coacher.review_due`.
- Human escalation/referral workflows for crisis, clinical, legal, tax, debt-enforcement, and regulated-investment issues.
- Automated tests in CI for container build, ingress paths, state migration, API permissions, and notification failure modes.
- AppArmor profile after observing the exact runtime access pattern.

## Hard boundaries

- No autonomous money movement, trades, purchases, creditor contact, or messages to other people.
- No diagnosis or psychotherapy claims.
- No Israeli investment advice presented as licensed advice.
- No sensitive details in phone notification text by default.
