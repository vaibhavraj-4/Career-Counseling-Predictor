# 🎯 Career Counseling Predictor

A free, GenAI-powered tool that gives you a **career roadmap** with an honest
**risk assessment** — based on your education, budget, and goals.

Built with Python + Streamlit + Google Gemini (free tier). Suggestion-based only.

📚 Full plain-language planning docs are in the [`docs/`](docs/) folder — start with
[`docs/01-overview.md`](docs/01-overview.md).

---

## Setup (one time)

**1. Install Python** (3.10 or newer) from https://python.org if you don't have it.

**2. Get a free Gemini API key**
- Go to https://aistudio.google.com/apikey
- Sign in with a Google account → **Create API key** → copy it.

**3. Add your key**
- Open the `.env` file in this folder.
- Replace `paste_your_key_here` with your key. Save.

**4. Install the tools** (run in a terminal inside this folder):
```bash
pip install -r requirements.txt
```

---

## Run it

```bash
streamlit run app.py
```

Your browser opens automatically. Fill the form, click **Get my roadmap**. 🚀

---

## Features (all phases complete ✅)

- **Career roadmap** — step-by-step path from where you are to your goal
- **Cost estimate** — approximate money needed
- **Risk score (1–10)** — with a colour-coded meter
- **Honest risk assessment** — real warnings, not just good news
- **Live data** — current news (DuckDuckGo) + economy & country facts (World Bank)
- **Examples** — one-click sample inputs in the sidebar
- **Download** — save any roadmap as a Markdown file
- **Transparency** — see exactly which live data was used

## Project files

| File | Purpose |
|------|---------|
| `app.py` | The web app (UI, risk meter, examples, download) |
| `prompts.py` | The "smart question" template + safety rules |
| `data_sources.py` | Live data: World Bank economy/facts + DuckDuckGo news |
| `requirements.txt` | List of free tools to install |
| `.env` | Your private API key (never shared) |
| `docs/` | Simple-language planning documents + deployment guide |

---

## Put it online for free

See [`docs/06-deployment.md`](docs/06-deployment.md) — deploy to Streamlit
Community Cloud or Hugging Face Spaces in a few minutes.
