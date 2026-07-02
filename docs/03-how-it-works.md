# How It Works (explained simply)

*A slightly deeper look at each part — still in easy language.*

---

## Part 1 — The Input (getting your details)

We show a simple form on a web page. It asks:

| Question | Why we ask |
|----------|-----------|
| Current education | To know your starting point |
| Field of interest | To give advice for the right area |
| Budget / money | So advice fits what you can afford |
| Career goal | The destination we plan a path to |
| Target country (optional) | For location-specific advice |

Think of this like telling a human counselor about yourself.

---

## Part 2 — The Prompt (turning details into a good question)

The AI is only as good as the question we ask it. So we write a **template** —
a fill-in-the-blanks question — like:

> "A student has [education], wants to become [goal] in [country] with a
> [budget] budget. Give a step-by-step roadmap, estimated costs, honest risks,
> and a final verdict. Only give suggestions."

We fill the blanks with the user's answers. This lives in `prompts.py`.

---

## Part 3 — The AI Brain (Google Gemini)

- We send the finished question to **Gemini** over the internet.
- Gemini reads it and writes a detailed, structured answer.
- We use a **free API key** (a password that lets our app talk to Gemini).
- The key is kept secret in a `.env` file — never shown in the code.

---

## Part 4 — Live Data (Phase 2 upgrade)

This is what makes it special. Before asking Gemini, we quietly gather **fresh facts**:

```mermaid
flowchart LR
    Q[User mentions a country] --> S1[DuckDuckGo: latest news]
    Q --> S2[World Bank: economy numbers]
    Q --> S3[REST Countries: basic facts]
    S1 & S2 & S3 --> P[Add all this to the question]
    P --> G[Gemini gives an up-to-date answer]
```

Why? Because AI's built-in knowledge can be **out of date**. Live data keeps
the safety and economy advice **current**. This technique is called **RAG**
(Retrieval-Augmented Generation) — a fancy name for "look things up first, then answer."

---

## Part 5 — The Output (what you see)

The answer is shown in clear sections:

- 🗺️ **Roadmap** — numbered steps
- 💰 **Costs** — rough money estimate
- ⚠️ **Risks** — honest warnings
- ✅ **Verdict** — the bottom line

---

## Part 6 — The Safety Layer

We instruct the AI to always:
- Give **suggestions**, not promises
- **Show risks**, not hide them
- **Avoid recommending** countries in war or economic collapse

➡️ **Next:** open `04-plan-and-phases.md` for the step-by-step build plan.
