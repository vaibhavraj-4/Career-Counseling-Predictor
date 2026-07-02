# Project Mindmap

*A picture of the whole project. If the diagrams don't show, install the
"Markdown Preview Mermaid Support" extension in VS Code, or view this file on GitHub.*

---

## 1. The Big Mindmap (everything at a glance)

```mermaid
mindmap
  root((Career<br/>Predictor))
    User Input
      Current education
      Field of interest
      Budget / money limits
      Career goal
      Target country
    The AI Brain
      Google Gemini
      Prompt template
      Understands the request
    Live Data (Phase 2)
      DuckDuckGo news search
      World Bank economy
      REST Countries facts
      GDELT events
    The Output
      Step-by-step roadmap
      Cost estimate
      Risk assessment
      Final verdict
    Safety Rules
      Suggestion only
      Always show risks
      Avoid war / unstable countries
    The Tools (all free)
      Python
      Streamlit UI
      dotenv for secret key
```

---

## 2. How information flows (simple version)

```mermaid
flowchart TD
    A[You fill a form] --> B[App builds a smart question]
    B --> C{Phase 2 on?}
    C -->|No| E[Send to Gemini AI]
    C -->|Yes| D[Add live news + economy data]
    D --> E
    E --> F[AI writes roadmap + risks]
    F --> G[Show result on screen]
```

---

## 3. The three building blocks

```mermaid
flowchart LR
    subgraph INPUT[1. INPUT]
      I1[Your details]
    end
    subgraph THINK[2. THINKING]
      T1[Gemini AI]
      T2[Live data - later]
    end
    subgraph OUTPUT[3. OUTPUT]
      O1[Roadmap]
      O2[Costs]
      O3[Risks]
      O4[Verdict]
    end
    INPUT --> THINK --> OUTPUT
```

---

## 4. In plain words

1. **You** give your details.
2. The **app** turns them into a good question.
3. (Later) it also grabs **fresh info** about the country.
4. **Gemini AI** thinks and writes a helpful answer.
5. **You** see a clean roadmap with honest risks.

➡️ **Next:** open `03-how-it-works.md` for a bit more detail on each part.
