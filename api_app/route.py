
from fastapi import FastAPI
from fastapi import Request
from pydantic import BaseModel
import os
from pydantic import BaseModel, Field
from pathlib import Path
#Telnyx SDK verify → Voice API Application mein primary + failover webhook configure
#  → Vercel deploy → Telnyx Call Control API se real outbound call → 
# webhook events handle → call audio AssemblyAI ko bhejo → transcription receive → end-to-end test.
import json
from fastapi import FastAPI, Request

from main import functionlocationgoogle


app = FastAPI()

JSON_FILE = Path(__file__).resolve().parent / "companies.json"


class LocationRequest(BaseModel):
    location: str
    name: str


@app.post("/postlocation/")
def functionroute(request: LocationRequest):
    search_input = " ".join(
        value.strip()
        for value in (request.location, request.name)
        if value.strip()
    )

    result = functionlocationgoogle(search_input)

    return {"success": True, "data": result}


def functiongetextraction():
    if not JSON_FILE.exists():
        return {"total": 0, "businesses": []}

    with open(JSON_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@app.get("/getcompanies/")
def functiongetcompanies():
    result = functiongetextraction()
    return {"success": True, "data": result}


@app.post("/gettelynx/")
async def functionanalyzewebhook(request: Request):
    webhook_data = await request.json()

    return {
        "success": True,
        "message": "Telnyx webhook received",
        "data": webhook_data
    }

