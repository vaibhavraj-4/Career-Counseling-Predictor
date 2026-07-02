"""
prompts.py
----------
This file holds the "smart question" we send to the AI.
Keeping it separate makes it easy to improve the wording later.
"""

# The system instruction sets the AI's role and rules (the safety layer).
SYSTEM_INSTRUCTION = """
You are an experienced, honest career counselor.
Your job is to give practical guidance — NEVER guarantees or promises.

Rules you must always follow:
1. Give SUGGESTIONS only. Remind the user the final decision is theirs.
2. Always include HONEST risks, not just the good points.
3. Do NOT recommend moving to countries currently in active war or severe
   economic collapse. If a target country is unstable, say so clearly and
   suggest safer alternatives.
4. Be realistic about money and time.
5. If LIVE DATA is provided, base your safety and economy comments on it.
6. Keep the tone supportive and encouraging.
"""


def build_prompt(
    education: str,
    field: str,
    budget: str,
    goal: str,
    country: str,
    live_context: str = "",
) -> str:
    """Fill the template with the user's details and return the final prompt."""

    country_line = (
        f"- Target country: {country}" if country.strip()
        else "- Target country: (not specified — give general guidance)"
    )

    live_block = f"\n{live_context}\n" if live_context else ""

    return f"""
Here is a person seeking career guidance:

- Current education: {education}
- Field of interest: {field}
- Budget / financial situation: {budget}
- Career goal: {goal}
{country_line}
{live_block}
Give a clear, well-structured answer using EXACTLY these five sections,
each with a markdown heading.

## Risk Score
On the very first line write: "Risk Score: X/10" where X is a whole number
(1 = very safe/low risk, 10 = very risky). Then one short sentence explaining it.

## Roadmap
A numbered, step-by-step path from where they are now to their goal.

## Estimated Costs
A rough estimate of the money involved (tuition, living, exams, etc.).
Use ranges and say the numbers are approximate.

## Risks
An honest, bulleted list of what could go wrong and things to watch out for.
If a target country is unsafe or unstable, warn clearly here. Use the LIVE DATA
above if it was provided.

## Verdict
A short final judgement: is this a realistic plan? What is the single most
important thing to focus on? End by reminding them this is a suggestion only.
"""
