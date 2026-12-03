import os
import telnyx
from dotenv import load_dotenv

# 1. Load environment variables
load_dotenv()

# 2. Get Telnyx API credentials
TELNYX_API_KEY = os.getenv("TELNYX_API_KEY")

# 3. Configure SDK
if TELNYX_API_KEY:
    telnyx.api_key = TELNYX_API_KEY
    print("Telnyx SDK configured successfully")
else:
    print("Telnyx API key missing")