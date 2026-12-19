# OpsMemory — Docker + Hindsight + Groq

Interactive software incident assistant for a hackathon demo.

## Included
- Streamlit UI with guided demo, incident reporting, AI investigation, Hindsight Memory Lab, feedback, incident explorer and insights.
- 12 synthetic software incidents across APIs, databases, authentication, deployment, crashes, security and storage.
- Hindsight REST calls for retain, recall and reflect.
- Groq-powered explanation when `GROQ_API_KEY` is configured.
- Docker Compose for OpsMemory and self-hosted Hindsight.

## Start
1. Install and start Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Set `HINDSIGHT_LLM_API_KEY` to a supported key for Hindsight's internal extraction/reasoning model. Set `GROQ_API_KEY` for OpsMemory response generation.
4. Start: `docker compose up --build`
5. Open OpsMemory at http://localhost:8501 and Hindsight control plane at http://localhost:9999. Hindsight API is http://localhost:8888.
6. Create a memory bank with ID `opsmemory` in the Hindsight control plane if it is not already present.
7. Open Memory Lab and click **Seed sample incidents into Hindsight**.
8. Try the guided demo, then use different inputs in Investigate with AI.

## Demo inputs
- ShopEase / Database / Login API returns HTTP 500 / connection acquisition timeout
- PayFlow / API / Payment API returns HTTP 502 / upstream processor unavailable
- FleetDesk / Application Crash / Worker exits / malformed CSV
- DataBoard / Deployment / Container health check fails / probe path changed
- ClinicFlow / Security / Unexpected administrator login / unfamiliar location
- NewApp / API / HTTP 504 / new unknown gateway timeout

## Important
Hindsight API calls use documented REST paths for retain, recall and reflect. The bank must exist first.
The Hindsight container's internal extraction model requires a provider key; Groq powers the OpsMemory answer generation.
This package has not been executed against your Docker host or API accounts. Validate the exact image release,
provider settings and model availability before the live demo. Do not claim a successful end-to-end run until tested.

All sample incidents are synthetic. Recommendations are decision support only, never automatic production fixes.
