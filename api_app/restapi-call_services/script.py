import os
from dotenv import load_dotenv
import assemblyai as aai
from gtts import gTTS
#Pehle AssemblyAI Dashboard se API Key leni hogi → Backend mein Authorization:
#  YOUR_API_KEY header configure hoga → Audio Upload (POST /v2/upload) → Transcription
#  (POST /v2/transcript) → Result Retrieve (GET /v2/transcript/{transcript_id});
#  is basic Pre-recorded STT flow mein 3 endpoints (2 POST + 1 GET), teeno
#  par API-key authorization required hai.
load_dotenv()

usercredentials = os.getenv("ASSEMBLY_API_KEY")

def functionauthorization(usercredentials):
    if not usercredentials:
        raise ValueError("ASSEMBLY_API_KEY not found in .env")

    aai.settings.api_key = usercredentials
    print("AssemblyAI API configured successfully")


def functionspeech(userinputspeech):
    tts = gTTS(text=userinputspeech, lang="en")
    tts.save("speech.mp3")
    print("Audio file generated: speech.mp3")

    transcriber = aai.Transcriber()
    transcript = transcriber.transcribe("speech.mp3")

    print("Transcription:", transcript.text)


functionauthorization(usercredentials)

userinputspeech = "Hello, who is this?"
functionspeech(userinputspeech)