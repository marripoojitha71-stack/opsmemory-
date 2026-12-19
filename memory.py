import requests
from app.config import HINDSIGHT_URL,HINDSIGHT_KEY,BANK_ID
class HindsightMemory:
 def __init__(self):
  self.headers={"Content-Type":"application/json"}
  if HINDSIGHT_KEY: self.headers["Authorization"]="Bearer "+HINDSIGHT_KEY
 def request(self,method,path,body=None):
  r=requests.request(method,HINDSIGHT_URL+path,headers=self.headers,json=body,timeout=25)
  r.raise_for_status(); return r.json() if r.content else {}
 def health(self):
  try:
   r=requests.get(HINDSIGHT_URL+"/health",timeout=3); return r.status_code<500
  except requests.RequestException: return False
 def retain(self,content,context="software_incident"):
  return self.request("POST",f"/v1/default/banks/{BANK_ID}/memories",{"items":[{"content":content,"context":context}]})
 def recall(self,query):
  data=self.request("POST",f"/v1/default/banks/{BANK_ID}/memories/recall",{"query":query})
  return data.get("results",[])
 def reflect(self,query,context=""):
  return self.request("POST",f"/v1/default/banks/{BANK_ID}/reflect",{"query":query,"context":context})
