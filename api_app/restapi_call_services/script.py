import os
from dotenv import load_dotenv
import assemblyai as aai
from pathlib import Path
from gtts import gTTS
# AssemblyAI apikey ->sdk integrated;
load_dotenv()

usercredentials = os.getenv("ASSEMBLY_API_KEY")

def functionauthorization(usercredentials):
    if not usercredentials:
        raise ValueError("ASSEMBLY_API_KEY not found in .env")

    aai.settings.api_key = usercredentials
    print("AssemblyAI API configured successfully")

def functionspeech():
    voice = str(Path(__file__).resolve().parent / "speech.mp3")

    transcriber = aai.Transcriber()
    transcript = transcriber.transcribe(voice)

    print("Transcription:", transcript.text)


functionauthorization(usercredentials)
if __name__ == "__main__":
    functionspeech()

#Telnyx Dashboard → API Keys se API Key lo → pip install telnyx → 
# .env mein key set karo → Call Control Application banao → 
# Outbound Voice Profile configure karo → Python SDK se client.calls.dial() 
# use karke international call initiate karo.
telynxapi = os.getenv("TELNYX_API_KEY")

def functiontelynx(telynxapi):
    if not telynxapi:
        raise ValueError("TELNYX_API_KEY not found in .env")

    from telnyx import Telnyx
    client = Telnyx(api_key=telynxapi)
    print("Telnyx SDK configured successfully")
    return client

telnyx_client = functiontelynx(telynxapi)