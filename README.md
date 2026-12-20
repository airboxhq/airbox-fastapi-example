# Airbox FastAPI example

Send and receive WhatsApp and Instagram messages with [Airbox](https://airboxhq.dev) from a FastAPI route: one REST API for both. The example sends on WhatsApp. To send on Instagram, set `channel` to `instagram` and `to` to the `from` of the customer's message.

## Run it

1. Get a test key: sign up at [app.airboxhq.dev/signup](https://app.airboxhq.dev/signup). A test key sends to a simulator, so nothing reaches a real phone.
2. Put it in the environment:

   ```bash
   export AIRBOX_API_KEY=your-test-key
   ```

3. Install and start the server:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app
   ```

Then send a message:

```bash
curl -X POST http://127.0.0.1:8000/send-text
```

## Receive webhooks

Customers' replies come to `/webhooks`. On the Webhook page of your Airbox account set `https://<your-host>/webhooks`, then copy the signing secret into `AIRBOX_WEBHOOK_SECRET` in the environment. The route is in `main.py`. It checks the signature with the SDK and prints each message.

## Docs

The [docs](https://airboxhq.dev/docs) cover every call, and [llms-full.txt](https://airboxhq.dev/llms-full.txt) gives a coding agent the whole API in one file.

- [Quickstart](https://airboxhq.dev/docs/quickstart) and [test mode](https://airboxhq.dev/docs/test-mode).
- [The Python SDK's page](https://airboxhq.dev/docs/sdks/python): every call with its endpoint.
- [Airbox for FastAPI](https://airboxhq.dev/for/fastapi).
- [Webhooks](https://airboxhq.dev/docs/webhooks): events, signatures and retries.
- [Connecting a client](https://airboxhq.dev/docs/connecting).

## License

MIT
