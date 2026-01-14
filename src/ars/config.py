import os
from dotenv import load_dotenv
from agents import set_default_openai_api

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY","")
OPENAI_MODEL = os.getenv("OPENAI_MODEL","gpt-4o-mini")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is not set")

set_default_openai_api(OPENAI_API_KEY,OPENAI_MODEL)

