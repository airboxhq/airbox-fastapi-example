# AGENTS.md

Airbox FastAPI example: send and receive WhatsApp and Instagram messages from a FastAPI route. Airbox is one REST API for WhatsApp and Instagram messages, on Meta's official API.

## Run it

1. Put a test key in `AIRBOX_API_KEY`, in the environment. A test key starts with `abx_test_`, and a person gets one at https://app.airboxhq.dev/signup. Never commit a key or print it.

2. Install and start the server:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app
   ```

3. Send a message:

   ```bash
   curl -X POST http://127.0.0.1:8000/send-text
   ```

## Webhooks

Replies and statuses come to `/webhooks` as signed events. `AIRBOX_WEBHOOK_SECRET`, in the environment, holds the signing secret from the Webhook page of the Airbox account. Keep the signature check, so a forged event is never handled.

## The simulator

A test key sends on the simulator: a message passes the same checks as a live one, and nothing reaches a customer or Meta. `POST /v1/test/inbound` writes as a customer, and its `message.received` event comes to the webhook. A live key starts with `abx_live_` and sends for real, so use one only when the person asks.

## Code

- `main.py`: the routes: `POST /send-text` sends, `POST /webhooks` receives.

## More

- Set Airbox up in another project: https://airboxhq.dev/agent-setup/SKILL.md
- The docs: https://airboxhq.dev/docs
- For agents: https://airboxhq.dev/llms.txt indexes the docs, and https://airboxhq.dev/llms-full.txt holds them in one file.
