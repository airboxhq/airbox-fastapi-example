import os

from fastapi import FastAPI
from airboxhq import AsyncAirbox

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
