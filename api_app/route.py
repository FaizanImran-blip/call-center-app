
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
from restapi_call_services.script import telnyx_client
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


class TelnyxRequest(BaseModel):
    to: str
    from_: str

@app.post("/telynxpost/")
def functiontelynxpost(request: TelnyxRequest):
    return {"success": True, "message": "Telnyx POST route working"}



@app.post("/telnyx-webhook/")
async def telnyx_webhook(request: Request):
    event = await request.json()
    print("Telnyx Webhook Event:", event)
    return {"success": True}

#telynx endpoints:
#POST /v2/calls — Outbound call
#POST /v2/calls/{call_control_id}/actions/streaming_start — Start audio streaming
#POST /v2/calls/{call_control_id}/actions/streaming_stop — Stop audio streaming
#POST /v2/calls/{call_control_id}/actions/transcription_start — Start transcription
#POST /v2/calls/{call_control_id}/actions/transcription_stop — Stop transcription
#POST /v2/calls/{call_control_id}/actions/hangup — End call
#GET /v2/calls/{call_control_id} — Get call details
#POST /telnyx-webhook/ — Receive Telnyx webhook events (your FastAPI endpoint).


#-----------------
# POST schema:

# 1. POST /v2/calls
# Required: connection_id, to, from
# Optional: webhook_url, client_state, command_id, timeout_secs


# 2. POST /actions/streaming_start
# Required: None (check API schema)
# Optional: stream_url, stream_track, stream_codec,
# stream_bidirectional_mode

# 3. POST /actions/streaming_stop
# Required: call_control_id (URL path)
# Usually no request body required.

# 4. POST /actions/transcription_start
# Required: None (check API schema)
# Optional: language, transcription_engine,
# transcription_tracks, client_state, command_id

# 5. POST /actions/transcription_stop
# Required: call_control_id (URL path)
# Usually no request body required.

# 6. POST /actions/hangup
# Required: call_control_id (URL path)
# Optional: client_state, command_id

# 7. GET /v2/calls/{call_control_id}
# Required: call_control_id (URL path)
# No request body.

# 8. POST /telnyx-webhook/ (FastAPI endpoint)
# Telnyx sends event JSON containing:
# data.event_type
# data.payload
# event metadata

