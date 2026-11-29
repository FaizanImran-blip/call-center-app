#Pehle AssemblyAI Dashboard se API Key leni hogi → 
# Backend mein Authorization: YOUR_API_KEY header 
# configure hoga → Audio Upload (POST /v2/upload) 
# → Transcription (POST /v2/transcript) → 
# Result Retrieve (GET /v2/transcript/{transcript_id});
#  is basic Pre-recorded STT flow mein 3 endpoints (2 POST + 1 GET),
#  teeno par API-key authorization required hai.
import os
from dotenv import load_dotenv
import assemblyai as aai

load_dotenv()

usercredentials = os.getenv("ASSEMBLY-API-KEY")

def functionauthorization(usercredentials):
    if not usercredentials:
        raise ValueError("ASSEMBLY-API-KEY not found in .env")

    aai.settings.api_key = usercredentials

    print("AssemblyAI API configured successfully")

functionauthorization(usercredentials)
