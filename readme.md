# CareerCopilot AI

**Summary** Upload a PDF resume, get an AI summary, actionable skill-gap suggestions and a personalized roadmap — plus job recommendations from LinkedIn & Naukri. Built with Streamlit, OpenAI and Apify.

---

## Why this project?

- Quickly understand strengths and gaps in a resume.
- Generate targeted job-search keywords and fetch relevant listings.
- Lightweight demo for integrating LLMs + web-scraping actors.

## Features

- Resume text extraction (PDF)
- AI-powered resume summary, skill-gap analysis, and career roadmap
- Job recommendations from LinkedIn & Naukri via Apify actors
- Optional MCP tools for agent integrations

## Quick start — run locally (Windows)

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Add environment variables (create a `.env` in project root):

```env
OPEN_API_KEY=<your-openai-key>
APIFY_API_TOKEN=<your-apify-token>
```

3. Start the app:

```bash
streamlit run app.py
```

Visit http://localhost:8501 and upload a PDF resume.

---

## Example usage (what it does)

- Upload resume → extracts text → AI summarizes skills & experience
- Generates missing skill recommendations and a 3–6 month roadmap
- Optionally fetches job listings using extracted job keywords

## Important files

- `app.py` — Streamlit UI and workflow
- `src/helper.py` — PDF extraction + OpenAI client
- `src/job_api.py` — Apify actor calls for job listings
- `mcp_server.py` — optional MCP tool wrapper

## Notes & troubleshooting

- Ensure `OPEN_API_KEY` and `APIFY_API_TOKEN` are set in `.env`.
- The OpenAI env var in the code is `OPEN_API_KEY` (check `src/helper.py`).
- If job scraping fails, verify your Apify token and actor availability.
