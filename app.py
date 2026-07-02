"""
app.py
------
The complete application: a Streamlit web page + Gemini AI + live data.

Run it with:   streamlit run app.py
"""

import os
import re

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_INSTRUCTION, build_prompt
from data_sources import gather_live_context

# Which free Gemini model to use.
MODEL_NAME = "gemini-2.5-flash"

# Load the secret API key from the .env file.
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY", "").strip()


# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Career Counseling Predictor", page_icon="🎯", layout="centered")

st.title("🎯 Career Counseling Predictor")
st.caption(
    "Get a personalised career roadmap with an honest risk assessment. "
    "Powered by free AI — for guidance only, not professional advice."
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def get_client():
    """Create the Gemini client, or show a friendly error if the key is missing."""
    if not API_KEY or API_KEY == "paste_your_key_here":
        st.error(
            "No Gemini API key found. Open the **.env** file, paste your free key "
            "from https://aistudio.google.com/apikey, then restart the app."
        )
        st.stop()
    return genai.Client(api_key=API_KEY)


def extract_risk_score(text: str):
    """Find 'Risk Score: X/10' in the answer and return X as int, or None."""
    match = re.search(r"Risk\s*Score:\s*(\d{1,2})\s*/\s*10", text, re.IGNORECASE)
    if match:
        score = int(match.group(1))
        return max(1, min(10, score))
    return None


# ---------------------------------------------------------------------------
# Sidebar: examples + options
# ---------------------------------------------------------------------------
EXAMPLES = {
    "— none —": {},
    "Master's in Germany (CS)": {
        "education": "Bachelor's in Computer Science",
        "field": "Data Science / AI",
        "budget": "Limited",
        "goal": "Do a Master's abroad and work as an AI engineer",
        "country": "Germany",
    },
    "Medicine in India": {
        "education": "12th grade (PCB), scored 85%",
        "field": "Medicine",
        "budget": "Moderate",
        "goal": "Become a doctor (MBBS then specialise)",
        "country": "India",
    },
    "Design career switch": {
        "education": "Bachelor's in Commerce",
        "field": "UX / Product Design",
        "budget": "Very limited",
        "goal": "Switch careers into UX design within 2 years",
        "country": "",
    },
}

with st.sidebar:
    st.header("⚙️ Options")
    use_live = st.toggle(
        "Use live data (news + economy)",
        value=True,
        help="Looks up current news, economy and country facts before answering. "
        "Turn off for faster, offline-style answers.",
    )
    st.divider()
    st.subheader("Try an example")
    chosen = st.selectbox("Load sample inputs", list(EXAMPLES.keys()))
    ex = EXAMPLES.get(chosen, {})
    st.divider()
    st.caption(f"Model: `{MODEL_NAME}` · Free tier")


# ---------------------------------------------------------------------------
# Input form
# ---------------------------------------------------------------------------
with st.form("career_form"):
    st.subheader("Tell us about yourself")

    education = st.text_input(
        "Current education",
        value=ex.get("education", ""),
        placeholder="e.g. Bachelor's in Computer Science",
    )
    field = st.text_input(
        "Field of interest",
        value=ex.get("field", ""),
        placeholder="e.g. Data Science / Medicine / Design",
    )
    budget_options = ["Very limited", "Limited", "Moderate", "Comfortable", "No constraint"]
    budget_default = ex.get("budget", "Limited")
    budget = st.selectbox(
        "Budget / financial situation",
        budget_options,
        index=budget_options.index(budget_default) if budget_default in budget_options else 1,
    )
    goal = st.text_area(
        "Your career goal",
        value=ex.get("goal", ""),
        placeholder="e.g. Do a Master's abroad and work as an AI engineer",
    )
    country = st.text_input(
        "Target country (optional)",
        value=ex.get("country", ""),
        placeholder="e.g. Germany",
    )

    submitted = st.form_submit_button("Get my roadmap 🚀", use_container_width=True)


# ---------------------------------------------------------------------------
# When the user submits
# ---------------------------------------------------------------------------
if submitted:
    if not education.strip() or not field.strip() or not goal.strip():
        st.warning("Please fill in your education, field of interest, and career goal.")
        st.stop()

    client = get_client()

    # 1. Gather live data (Phase 2) if enabled and a country was given.
    live_context, raw = "", {}
    if use_live and country.strip():
        with st.spinner(f"Looking up the latest on {country}..."):
            live_context, raw = gather_live_context(country, field)

    # 2. Build the prompt and ask Gemini.
    prompt = build_prompt(education, field, budget, goal, country, live_context)

    with st.spinner("Thinking through your options..."):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    temperature=0.7,
                ),
            )
            answer = response.text or ""
        except Exception as error:  # noqa: BLE001 - show any problem simply
            st.error(f"Something went wrong talking to the AI:\n\n{error}")
            st.stop()

    # 3. Show a risk score metric if we can find one.
    st.divider()
    score = extract_risk_score(answer)
    if score is not None:
        col1, col2 = st.columns([1, 3])
        with col1:
            st.metric("Risk Score", f"{score}/10")
        with col2:
            level = "Low" if score <= 3 else "Medium" if score <= 6 else "High"
            colour = "green" if score <= 3 else "orange" if score <= 6 else "red"
            st.markdown(f"### :{colour}[{level} risk]")
            st.progress(score / 10)

    # 4. Show the full answer.
    st.markdown(answer)

    # 5. Let the user download the result.
    st.download_button(
        "⬇️ Download this roadmap",
        data=answer,
        file_name="career_roadmap.md",
        mime="text/markdown",
    )

    # 6. Show the live data we used (transparency).
    if raw and (raw.get("facts") or raw.get("economy") or raw.get("news")):
        with st.expander("🔎 Live data used for this answer"):
            if raw.get("facts"):
                st.write("**Country facts:**", raw["facts"])
            if raw.get("economy"):
                st.write("**Economy (World Bank):**", raw["economy"])
            if raw.get("news"):
                st.write("**Recent news:**")
                for n in raw["news"]:
                    st.write(f"- {n['title']} — {n.get('source','')}")

    st.divider()
    st.info(
        "⚠️ This is an AI-generated suggestion to help you think — "
        "always double-check important details and talk to real advisors."
    )
