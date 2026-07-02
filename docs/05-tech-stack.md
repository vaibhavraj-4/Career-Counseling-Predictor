# Tech Stack — Every Free Tool We Use

*What each tool is, in plain words. Everything here is FREE — no credit card.*

---

## The tools

| Tool | What it is (simple) | Cost | Needs a key? |
|------|---------------------|------|--------------|
| **Python** | The programming language everything is written in | Free | No |
| **Streamlit** | Turns Python into a web page with forms & buttons | Free | No |
| **Google Gemini** | The AI "brain" that writes the advice | Free tier | Yes (free key) |
| **python-dotenv** | Keeps your secret key hidden in a `.env` file | Free | No |
| **ddgs** (DuckDuckGo) | Searches the web for latest news | Free | No |
| **World Bank API** | Gives economy numbers for countries | Free | No |
| **REST Countries API** | Gives basic facts about countries | Free | No |
| **GDELT** (optional) | Database of world news/events | Free | No |

---

## How they fit together

```mermaid
flowchart TD
    U[User] -->|uses| ST[Streamlit web page]
    ST -->|written in| PY[Python]
    ST -->|asks| GM[Gemini AI]
    ST -->|Phase 2: looks up| WEB[DuckDuckGo + World Bank + REST Countries]
    ENV[.env file] -.keeps secret.-> GM
```

---

## The free limits (so you know the boundaries)

- **Gemini free tier:** plenty for personal use and testing (limited requests
  per minute/day, but enough for this project). No billing needed.
- **DuckDuckGo / World Bank / REST Countries:** free public APIs, just be polite
  (don't spam thousands of requests per second).

---

## Files we will create (Phase 1)

```
career-predictor/
├── docs/               <- these planning docs (done)
│   ├── 01-overview.md
│   ├── 02-mindmap.md
│   ├── 03-how-it-works.md
│   ├── 04-plan-and-phases.md
│   └── 05-tech-stack.md
├── app.py              <- the main app (UI + logic)
├── prompts.py          <- the smart question template
├── requirements.txt    <- list of tools to install
├── .env                <- your secret Gemini key (private)
└── .gitignore          <- hides .env from GitHub
```

---

## Glossary (fancy words made simple)

| Word | Simple meaning |
|------|----------------|
| **API** | A way for our app to talk to another service (like Gemini) |
| **API key** | A password that proves we're allowed to use the service |
| **LLM** | "Large Language Model" — the type of AI that understands text |
| **Prompt** | The question/instructions we give the AI |
| **RAG** | "Look it up first, then answer" — feeding fresh data to the AI |
| **Deploy** | Put the app online so others can use it |

➡️ **You're all set!** When ready, say **"go"** and I'll start building Phase 1.
