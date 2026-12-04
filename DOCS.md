# HA Coacher documentation

## Install

1. In Home Assistant, add `https://github.com/daveinc/ha-coacher` as an app repository.
2. Install **HA Coacher**.
3. Configure `notification_service`, for example `notify.mobile_app_your_phone`.
4. Optionally set `conversation_agent_id` to the Home Assistant conversation agent you want to use.
5. Start the app and select **Open Web UI**. Ingress handles authentication; no second login is required.

The app listens internally on port 8099. The web client uses relative URLs so it works under Home Assistant’s changing Ingress path.

## Home Assistant notifications

The app uses the Home Assistant API made available to the app. Set `notification_service` to the exact notify service exposed by your mobile app integration. The app never stores a long-lived token in its own state.

Reminder text should be neutral. Do not include account numbers, balances, passwords, or sensitive clinical information in notifications.

## Conversation

When `conversation_agent_id` is configured, messages from the Talk tab are sent to Home Assistant’s conversation API. If it is not configured, the app records the message and returns a local coaching prompt rather than pretending to be an AI coach.

For the best conversation behavior, configure the selected Home Assistant conversation/LLM agent with the contents of `app/content/COACHER_PERSONA.md` as its system instructions. The add-on stores the research and persona contract so the runtime has a versioned source of truth.

## Data and boundaries

State is stored at `/data/state.json`, which Home Assistant persists for the app. The app does not move money, contact creditors, diagnose, or provide regulated investment advice. WHO-5 and CFPB scores are trend measures, not diagnoses or financial suitability assessments.

## Current limitations

- The app has the coaching intake, session board, reminders, persistence, and conversation bridge.
- It does not yet contain a proprietary AI model. The conversation bridge uses Home Assistant’s configured conversation agent.
- Reminder recurrence, delivery retries, quiet hours, and escalation policies are intentionally conservative in this first app cut and are documented in `REQUIREMENTS.md`.
