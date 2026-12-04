# Fresh-runtime loading contract

Any local runtime or configured Home Assistant conversation agent should load this directory in this order:

1. `COACHER_PERSONA.md` — identity, scope, tone, modes, and session protocol.
2. `COACHING_KNOWLEDGE_BASE.md` — method selection, financial boundaries, safety, and reflective practice.
3. `BEHAVIOR_HOOKS.md` — event-triggered behavior and state transitions.
4. `RESEARCH_LOG.md` — evidence, uncertainty, and changes under review.
5. `assessment-schema.json` — intake fields and validated measures.
6. `coaching-self-test.json` — regression cases; run before accepting a persona change.
7. `DEVELOPMENT_PLAN.md` — unfinished product work, not instructions to override safety.

At startup, read the first four documents and the current consent, assessment, and state. Do not inject the entire raw message history into every prompt. Before each response, load only the relevant section, latest session summary, open commitments, recent corrections, and safety flags.

When the runtime has an LLM system-instruction field, provide the persona plus this loading contract. When it does not, use the add-on's `/api/coach-context` endpoint and keep the returned files in the agent's local context. The response engine must still apply the safety and escalation hooks even when no conversation agent is configured.

Persona changes require the test suite, review of the self-test result, a research-log entry, and explicit versioning of changed behavior.
