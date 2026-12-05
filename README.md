# Airbox FastAPI example

Send WhatsApp and Instagram messages with [Airbox](https://airbox.kz/en) from a FastAPI route: one REST API for both. The example sends on WhatsApp. To send on Instagram, set `channel` to `instagram` and `to` to the `from` of the customer's message.

## Run it

1. Get a test key: sign up at [app.airbox.kz/signup](https://app.airbox.kz/signup). A test key sends to a simulator, so nothing reaches a real phone.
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

## Docs

The [docs](https://airbox.kz/en/docs) cover every call, and [llms-full.txt](https://airbox.kz/llms-full.txt) gives a coding agent the whole API in one file.

## License

MIT
