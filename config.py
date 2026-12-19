import os
from dotenv import load_dotenv
load_dotenv()
HINDSIGHT_URL=os.getenv("HINDSIGHT_API_URL","http://hindsight:8888").rstrip("/")
HINDSIGHT_KEY=os.getenv("HINDSIGHT_API_KEY","")
BANK_ID=os.getenv("HINDSIGHT_BANK_ID","opsmemory")
GROQ_KEY=os.getenv("GROQ_API_KEY","")
GROQ_MODEL=os.getenv("GROQ_MODEL","openai/gpt-oss-120b")
