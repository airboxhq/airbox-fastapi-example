import os

from fastapi import FastAPI, HTTPException, Request, Response
from airboxhq import AirboxError, AsyncAirbox, MessageReceivedEvent, WebhookVerificationError, verify_webhook

app = FastAPI()
client = AsyncAirbox(api_key=os.environ["AIRBOX_API_KEY"])


@app.post("/send-text")
async def send_text():
    try:
        data = await client.messages.send_text(
            to="+77011234567",
            body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
            channel="whatsapp",
            idempotency_key="order-1042",
        )
    except AirboxError as error:
        raise HTTPException(502, str(error)) from error

    return data


@app.post("/webhooks")
async def webhook(request: Request):
    try:
        event = verify_webhook(await request.body(), request.headers)
    except WebhookVerificationError:
        return Response(status_code=400)

    if isinstance(event, MessageReceivedEvent):
        print(event.data["from"], event.data.get("text", {}).get("body"))

    return Response(status_code=200)
