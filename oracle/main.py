import logging
import os
import httpx
from fastapi import FastAPI, HTTPException
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from otel import setup_otel

logging.basicConfig(level=logging.INFO)
setup_otel()

app = FastAPI()
FastAPIInstrumentor.instrument_app(app)
HTTPXClientInstrumentor().instrument()

DICE_ROLLER_URL = os.getenv("DICE_ROLLER_URL", "http://dice-roller:8080")
FORTUNE_TELLER_URL = os.getenv("FORTUNE_TELLER_URL", "http://fortune-teller:3000")

@app.get("/my-future")
async def get_fortune():
    async with httpx.AsyncClient() as client:
        # 1. Call dice-roller
        try:
            resp = await client.get(f"{DICE_ROLLER_URL}/rolldice/", timeout=5.0)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise HTTPException(status_code=502, detail=f"dice-roller error: {exc}")

        text = resp.text.strip()
        try:
            roll = int(text)
        except ValueError:
            raise HTTPException(status_code=502, detail="invalid response from dice-roller")

        # 2. Call fortune-teller with the roll as a query parameter
        try:
            fortune_resp = await client.get(f"{FORTUNE_TELLER_URL}/fortune", params={"dice": roll}, timeout=10.0)
            fortune_resp.raise_for_status()
            fortune_data = fortune_resp.json()
        except httpx.HTTPError as exc:
            raise HTTPException(status_code=502, detail=f"fortune-teller error: {exc}")

        return {
            "dice_roll": roll,
            "fortune": fortune_data.get("fortune")
        }