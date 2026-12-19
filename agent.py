import json
from groq import Groq
from app.config import GROQ_KEY,GROQ_MODEL
SYSTEM="""You are OpsMemory, a careful software incident assistant.
Use Hindsight memories as evidence, not certainty. Distinguish confirmed facts, hypotheses and unknowns.
Never invent incident history. Explain results in beginner-friendly language.
Give safe diagnostic checks, not automatic production changes. For security, payment, data loss or
critical incidents advise escalation, log preservation, approvals and runbooks. State confidence and why."""
def analyse(incident, memories):
 payload={"new_incident":incident,"hindsight_memories":memories}
 if not GROQ_KEY:
  return "Groq key is not configured. Retrieved memories are shown below; configure GROQ_API_KEY for AI analysis."
 c=Groq(api_key=GROQ_KEY)
 r=c.chat.completions.create(model=GROQ_MODEL,temperature=0.2,messages=[
 {"role":"system","content":SYSTEM},
 {"role":"user","content":"Analyse this incident using only the supplied evidence. Return: likely causes, matching history, safe checks, next step, confidence.\n"+json.dumps(payload,indent=2)}])
 return r.choices[0].message.content
