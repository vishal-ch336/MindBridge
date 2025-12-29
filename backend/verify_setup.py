
import os
from dotenv import load_dotenv
try:
    from groq import Groq
    print("✅ Groq library installed.")
except ImportError:
    print("❌ Groq library NOT installed.")
    exit(1)

load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")

if api_key:
    if api_key.startswith("gsk_"):
         print(f"✅ GROQ_API_KEY found: {api_key[:8]}...")
    else:
         print(f"⚠️  GROQ_API_KEY found but doesn't start with 'gsk_'. Check format.")
else:
    print("❌ GROQ_API_KEY not found in environment. Please check your .env file.")

print("\nTo test full connectivity, run the backend and send a request.")
