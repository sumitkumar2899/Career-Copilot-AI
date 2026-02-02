# CareerCopilot AI ⚙️

**A minimal Streamlit + Apify project that analyzes a PDF resume, suggests improvements, and returns job listings (LinkedIn, Naukri).**

---

## Summary

CareerCopilot AI extracts text from an uploaded resume, uses OpenAI to summarize skills/experience and recommend a roadmap, then fetches job listings from Apify actors for LinkedIn and Naukri.

- Primary UI: `app.py` (Streamlit)
- Job-scraping: `src/job_api.py` (Apify actors)
- Helpers: `src/helper.py` (PDF extraction + OpenAI client)
- MCP integration: `mcp_server.py` (exposes tools for external agents)

---

## Quick status (what I found) ✅⚠️

- ✅ Intent & structure are clear: resume → LLM analysis → job search.
- ⚠️ Critical runtime issues that will prevent `streamlit run app.py`:
  - `app.py` has a broken import (`from src.job_api import` with nothing imported).
  - Prompt strings are not interpolated (you pass `{resume_text}` literally instead of using f-strings).
  - `src/helper.py` uses `OPEN_API_KEY` (likely should be `OPENAI_API_KEY`).
  - `src/helper.py` references model `gpt-5o` (verify correct model name).
- ⚠️ `readme.md` is empty — added `README.md` with usage and developer notes.

---

## Quick start (local) — 2 steps

1. Create a `.env` file in repo root with the following keys:

```env
# required
OPENAI_API_KEY=sk-...
APIFY_API_TOKEN=act_...

# optional
STREAMLIT_SERVER_PORT=8501
```

2. Run the app:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Run the MCP server (optional):

```bash
python mcp_server.py
# or use the MCP CLI per the mcp docs if installed
```

---

## API / Code overview 🔧

- `src/helper.py`
  - Extracts text from PDFs (PyMuPDF) and calls OpenAI for chat completions.
  - Check/fix: env var name, client initialization, model name.

- `src/job_api.py`
  - Calls Apify actors to return LinkedIn/Naukri job listings (actor IDs are embedded).
  - Requires `APIFY_API_TOKEN` in `.env`.

- `app.py` (UI)
  - Upload resume → calls helper functions → displays summary, gaps, roadmap → optionally fetches jobs.
  - Check/fix: missing import(s), prompt interpolation, UX improvements.

- `mcp_server.py`
  - Exposes `fetchlinkedin` and `fetchnaukri` as MCP tools (wraps `src.job_api`).

---

## Known issues & recommended fixes (PR-ready) 🛠️

Priority (high → low):

1. Fix broken import in `app.py` (high)
   - Replace the bad line with: `from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs`
2. Fix prompt interpolation in `app.py` (high)
   - Use f-strings, e.g. `ask_openai(f"Summarize this resume...\n\n{resume_text}")`
3. Normalize OpenAI env var (high)
   - Use `OPENAI_API_KEY` consistently in `.env` and `src/helper.py`.
4. Verify OpenAI SDK usage & model name (medium)
   - Confirm the model string (e.g. `gpt-4o`, `gpt-4o-mini`) and the client call pattern.
5. Add error handling & timeouts around Apify actor calls (medium)
6. Add tests, CI, and a `LICENSE` (low)

I can implement these fixes in a follow-up commit—shall I proceed? ✅

---

## Security & privacy notes ⚠️

- Never commit `.env` with `OPENAI_API_KEY` or `APIFY_API_TOKEN` to the repo.
- Apify actor IDs are embedded in code; consider making them configurable via `.env`.
- Consider redacting sensitive resume data before logging or sending to third-party services.

---

## Developer checklist & recommended next work (short)

1. [ ] Fix `app.py` imports and prompt interpolation (blocking).
2. [ ] Rename env var to `OPENAI_API_KEY` in code and docs.
3. [ ] Add try/except + retries for Apify calls.
4. [ ] Add unit tests for `src/job_api.py` (mock Apify client).
5. [ ] Add GitHub Actions for lint + tests.

---

## Contribution

Contributions welcome — open an issue or PR. If you want I can open a PR with the high-priority fixes listed above.

---

## License

Add a `LICENSE` file (recommended: MIT) — none detected in the repo.

---

## Contact

Created by the project author. For automated help run `python -m pip install -r requirements.txt` and open an issue with `bug` in the title.

---

## Appendices — Quick fix snippets

- Fix import in `app.py`:

```py
- from src.job_api import
+ from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs
```

- Use f-string when calling `ask_openai`:

```py
summary = ask_openai(f"Summarize this resume...\n\n{resume_text}", max_tokens=500)
```

- Correct env var in `src/helper.py`:

```py
- OPENAI_API_KEY = os.getenv("OPEN_API_KEY")
+ OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
```

---

If you'd like, I can: (A) open a PR with the high-priority fixes, (B) run the app locally and produce screenshots, or (C) add unit tests and CI — which should I do next? 👇
