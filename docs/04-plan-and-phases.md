# Build Plan & Phases

*The exact steps we will follow, split into 3 phases.*

---

## Timeline at a glance

```mermaid
flowchart LR
    P1[Phase 1<br/>Career Counselor<br/>Basic working app] --> P2[Phase 2<br/>Add Live Data<br/>Geopolitics + economy] --> P3[Phase 3<br/>Polish + Deploy]
```

We finish **Phase 1** first so we have a real, working tool early. Then we upgrade.

---

## ✅ Phase 1 — Core Career Counselor (build first)

Goal: a working app that gives a roadmap + risk advice.

1. **Set up the project** — create folders and install free tools.
2. **Get a free Gemini API key** — from Google AI Studio (you do this once).
3. **Store the key safely** — in a `.env` file.
4. **Build the input form** — using Streamlit.
5. **Write the prompt template** — the smart question.
6. **Connect to Gemini** — send question, get answer.
7. **Display the result** — in clean sections.
8. **Test it** — run `streamlit run app.py` and try it.

**Result:** a usable career counselor running on your computer. 🎉

---

## 🔄 Phase 2 — Add Live Data (the geopolitical angle)

Goal: make answers reflect *current* world conditions.

9. **Add news search** — DuckDuckGo (`ddgs`), no key needed.
10. **Add economy data** — World Bank API (free).
11. **Add country facts** — REST Countries API (free).
12. **Merge data into the prompt** — so Gemini sees fresh facts.
13. **Add the safety filter** — flag unstable/war countries in the risk section.

**Result:** answers now use real, up-to-date information.

---

## ✨ Phase 3 — Polish & Share

Goal: make it look good and let others use it.

14. **Improve the layout** — nicer sections, maybe a risk score (1–10).
15. **Handle errors** — friendly messages if something fails.
16. **Add example inputs** — so first-time users can try quickly.
17. **Deploy for free** — Streamlit Community Cloud or Hugging Face Spaces.

**Result:** a shareable web app with a public link. 🌍

---

## What YOU need to do vs what I do

| Task | Who |
|------|-----|
| Get the free Gemini API key | **You** (once) |
| Install Python | **You** (once, if not installed) |
| Write all the code & files | **Me** |
| Create the docs | **Me** (done!) |
| Run and test | **We do together** |

➡️ **Next:** open `05-tech-stack.md` to see every free tool we use.
