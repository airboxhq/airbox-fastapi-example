import os

from fastapi import FastAPI, Request, Response
from airboxhq import AsyncAirbox
from standardwebhooks.webhooks import Webhook

app = FastAPI()
client = AsyncAirbox(api_key=os.environ["AIRBOX_API_KEY"])


@app.post("/send-text")
async def send_text():
    data = await client.messages.send_text(
        to="+77011234567",
        body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
        channel="whatsapp",
        idempotency_key="order-1042",
    )
    return data


@app.post("/webhooks")
async def webhook(request: Request):
    signer = Webhook(os.environ["WEBHOOK_SECRET"])

    try:
        event = signer.verify(await request.body(), dict(request.headers))
    except Exception:
        return Response(status_code=400)

    if event["type"] == "message.received":
        print(event["data"]["from"], event["data"].get("text", {}).get("body"))

    return Response(status_code=200)
