import streamlit as st, json, os
from app.data import load,save,add
from app.memory import HindsightMemory
from app.agent import analyse
st.set_page_config(page_title="OpsMemory",page_icon="🧠",layout="wide")
st.title("🧠 OpsMemory")
st.caption("Remember incidents • Learn from outcomes • Help teams troubleshoot safely")
mem=HindsightMemory(); items=load()
a,b,c,d=st.columns(4)
a.metric("Incidents",len(items)); b.metric("Successful",sum(x["outcome"]=="Successful" for x in items))
c.metric("Unsuccessful",sum(x["outcome"]=="Unsuccessful" for x in items)); d.metric("Hindsight","Online" if mem.health() else "Offline")
page=st.sidebar.radio("Explore OpsMemory",["🎯 Guided demo","➕ Report incident","🔎 Investigate with AI","🧠 Memory lab","📝 Feedback","📚 Incident explorer","📊 Insights"])
if page=="🎯 Guided demo":
 st.header("Start here: a familiar software problem")
 st.info("Scenario: ShopEase login API returns HTTP 500 during busy traffic. Can previous experience help?")
 st.code("POST /api/login → 500\nLog clue: database connection acquisition timeout")
 if st.button("Run the guided investigation",type="primary"):
  q="ShopEase login API HTTP 500 database connection acquisition timeout"
  try:
   hits=mem.recall(q); st.session_state.hits=hits
   st.session_state.answer=analyse({"application":"ShopEase","title":"Login API HTTP 500","description":q},hits)
   st.success(f"Hindsight returned {len(hits)} memories.")
  except Exception as e: st.error(f"Hindsight call failed: {e}. Check bank setup and service status.")
 if "answer" in st.session_state:
  st.subheader("AI investigation"); st.markdown(st.session_state.answer)
  with st.expander("Show raw Hindsight evidence"): st.json(st.session_state.hits)
elif page=="➕ Report incident":
 st.header("Report an incident")
 with st.form("report"):
  app=st.text_input("Application / service", "ShopEase")
  env=st.selectbox("Environment",["production","staging","development"])
  cat=st.selectbox("Category",["API","Database","Authentication","Deployment","Application Crash","Performance","Security","Storage","Other"])
  sev=st.select_slider("Severity",options=["Low","Medium","High","Critical"],value="Medium")
  title=st.text_input("Short title")
  desc=st.text_area("What happened? Include errors, symptoms and recent changes.")
  ok=st.form_submit_button("Save incident")
 if ok:
  if not app.strip() or not title.strip() or not desc.strip(): st.error("Application, title and description are required.")
  else:
   x=add({"application":app,"environment":env,"category":cat,"severity":sev,"title":title,"description":desc})
   st.success(f"Saved {x['id']} locally. Use Memory lab to retain it in Hindsight.")
elif page=="🔎 Investigate with AI":
 st.header("Ask OpsMemory about any software incident")
 with st.form("investigate"):
  app=st.text_input("Application", "PayFlow")
  cat=st.selectbox("Incident category",["API","Database","Authentication","Deployment","Application Crash","Performance","Security","Storage","Other"])
  title=st.text_input("Issue title", "Payment API returns HTTP 502")
  desc=st.text_area("Symptoms / error logs", "Intermittent 502 from upstream payment service.")
  go=st.form_submit_button("Recall memory and analyse",type="primary")
 if go:
  try:
   hits=mem.recall(" ".join([app,cat,title,desc]))
   answer=analyse({"application":app,"category":cat,"title":title,"description":desc},hits)
   st.session_state.hits=hits; st.session_state.answer=answer
   st.success(f"Found {len(hits)} Hindsight memories.")
  except Exception as e: st.error(f"Could not query Hindsight: {e}")
 if "answer" in st.session_state:
  st.markdown(st.session_state.answer)
  with st.expander("Evidence from Hindsight"): st.json(st.session_state.hits)
elif page=="🧠 Memory lab":
 st.header("Hindsight Memory Lab")
 st.write("This page lets the team demonstrate Retain, Recall and Reflect explicitly.")
 if st.button("Seed sample incidents into Hindsight"):
  try:
   for x in load():
    text=f"Incident {x['id']} | App {x['application']} | Category {x['category']} | Severity {x['severity']} | Title {x['title']} | Symptoms {x['description']} | Root cause {x['root_cause']} | Action {x['action']} | Outcome {x['outcome']}"
    mem.retain(text)
   st.success(f"Retained {len(load())} sample incidents in Hindsight bank.")
  except Exception as e: st.error(f"Retain failed: {e}. Confirm bank exists and Hindsight is ready.")
 q=st.text_input("Recall query","login HTTP 500 database connection timeout")
 if st.button("Recall memories"):
  try: st.json(mem.recall(q))
  except Exception as e: st.error(str(e))
 rq=st.text_input("Reflect question","What recurring software incident patterns and verified resolutions appear in this bank?")
 if st.button("Reflect across memory"):
  try: st.write(mem.reflect(rq).get("text","No reflection text returned."))
  except Exception as e: st.error(str(e))
elif page=="📝 Feedback":
 st.header("Record what actually worked")
 opts=load(); labels={f"{x['id']} · {x['title']}":x["id"] for x in opts}
 chosen=st.selectbox("Incident",list(labels))
 with st.form("feedback"):
  cause=st.text_area("Confirmed root cause")
  action=st.text_area("Action actually taken")
  outcome=st.selectbox("Outcome",["Successful","Partially successful","Unsuccessful","Inconclusive"])
  notes=st.text_area("Evidence / validation notes")
  submit=st.form_submit_button("Save feedback to local log and Hindsight")
 if submit:
  target=next(x for x in opts if x["id"]==labels[chosen])
  target.update({"root_cause":cause,"action":action,"outcome":outcome,"feedback_notes":notes})
  save(opts)
  try:
   mem.retain(f"Feedback for {target['id']} {target['title']}. Root cause: {cause}. Action: {action}. Outcome: {outcome}. Evidence: {notes}","verified_incident_feedback")
   st.success("Feedback saved locally and retained in Hindsight.")
  except Exception as e: st.warning(f"Saved locally, but Hindsight retain failed: {e}")
elif page=="📚 Incident explorer":
 st.header("Incident library")
 q=st.text_input("Search local records")
 for x in load():
  if not q or q.lower() in json.dumps(x).lower():
   with st.expander(f"{x['id']} · {x['application']} · {x['title']} · {x['outcome']}"):
    st.json(x)
elif page=="📊 Insights":
 st.header("Operations insights")
 xs=load(); cats={}; outs={}
 for x in xs: cats[x["category"]]=cats.get(x["category"],0)+1; outs[x["outcome"]]=outs.get(x["outcome"],0)+1
 st.subheader("Incidents by category"); st.bar_chart(cats)
 st.subheader("Outcomes"); st.bar_chart(outs)
 st.download_button("Export incident JSON",json.dumps(xs,indent=2),"opsmemory-incidents.json","application/json")
st.sidebar.markdown("---")
st.sidebar.caption("Prototype uses synthetic records. Verify every diagnosis. No production auto-remediation.")
