import os
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AI Learning Roadmap Generator",
    page_icon="🎓",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #0E1117; color: #FFFFFF; }
    .main-title { font-size: 2.25rem; font-weight: 800; color: #8EA5FF; }
    .subtitle { color: #B8C0CC; font-size: 1rem; }
    .stButton > button {
        background: #526DFF; color: white; border: 0;
        border-radius: 10px; padding: 0.7rem 1.2rem;
        font-weight: 700; width: 100%;
    }
    .stButton > button:hover { background: #4058D6; color: white; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="main-title">🎓 AI Learning Roadmap Generator</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="subtitle">Build a practical learning journey tailored to your goals.</div>',
    unsafe_allow_html=True,
)
st.divider()

MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


def get_api_key() -> str:
    """Read the Groq key from Streamlit secrets or an environment variable."""
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")


def generate_roadmap(
    domain: str,
    level: str,
    duration: str,
    hours_per_week: int,
    goal: str,
) -> str:
    api_key = get_api_key()
    if not api_key:
        raise ValueError(
            "Groq API key is missing. Add GROQ_API_KEY to Streamlit Secrets."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
Create a personalized, realistic learning roadmap using the details below.

LEARNER PROFILE
- Domain: {domain}
- Current skill level: {level}
- Total learning duration: {duration}
- Available study time: {hours_per_week} hours per week
- Goal: {goal}

ROADMAP REQUIREMENTS
1. Start with a short overview and state any assumptions.
2. Divide the journey into clearly named phases in a sensible learning order.
3. Give each phase a realistic time estimate that fits the total duration.
4. For each phase, list specific topics and briefly explain what the learner
   should understand or be able to do.
5. Include hands-on exercises and at least one suitable project per phase
   where practical.
6. Recommend relevant tools, technologies, and documentation.
7. Include measurable milestones and a final capstone project.
8. Adjust prerequisites and depth to the learner's current skill level.
9. Respect the weekly study-hour limit. Do not promise job readiness or mastery
   unless the plan reasonably supports that claim.
10. End with a suggested weekly study routine and advice for reviewing progress.

Use clear Markdown headings, concise explanations, and checklists.
Do not invent specific course URLs. If recommending resources, name reputable
official documentation or learning platforms.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an experienced learning mentor and curriculum designer. "
                    "Create structured, practical, realistic learning plans."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.5,
        max_tokens=5000,
    )

    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("The AI returned an empty response. Please try again.")
    return content


with st.form("roadmap_form"):
    st.subheader("🚀 Create your learning roadmap")

    left, right = st.columns(2)

    with left:
        domain = st.text_input(
            "Learning domain",
            placeholder="e.g. Python, Data Science, Cybersecurity",
            max_chars=100,
        )
        level = st.selectbox(
            "Current skill level",
            ["Beginner", "Intermediate", "Advanced"],
        )
        duration = st.selectbox(
            "Learning duration",
            ["1 Month", "3 Months", "6 Months", "9 Months", "12 Months"],
            index=2,
        )

    with right:
        hours = st.slider(
            "Available study hours per week",
            min_value=1,
            max_value=40,
            value=10,
        )
        goal = st.text_area(
            "Your learning goal (optional)",
            placeholder="e.g. Build projects and prepare for an entry-level role",
            max_chars=500,
        )

    submitted = st.form_submit_button("✨ Generate my learning roadmap")

if submitted:
    if not domain.strip():
        st.warning("Please enter a learning domain.")
    else:
        try:
            with st.spinner("Your AI mentor is building the roadmap..."):
                roadmap = generate_roadmap(
                    domain=domain.strip(),
                    level=level,
                    duration=duration,
                    hours_per_week=hours,
                    goal=goal.strip() or "Build practical knowledge",
                )
            st.session_state["roadmap"] = roadmap
            st.session_state["roadmap_domain"] = domain.strip()
        except Exception as exc:
            st.error(f"Could not generate the roadmap: {exc}")
            st.caption(
                "Check that your Groq API key is valid and that GROQ_MODEL "
                "is an available model ID in your Groq account."
            )

if st.session_state.get("roadmap"):
    st.divider()
    st.subheader(
        f"📚 Your roadmap: {st.session_state.get('roadmap_domain', 'Learning plan')}"
    )
    st.markdown(st.session_state["roadmap"])
    st.download_button(
        "⬇️ Download roadmap (.md)",
        data=st.session_state["roadmap"],
        file_name="learning_roadmap.md",
        mime="text/markdown",
    )

st.divider()
st.caption("AI Learning Roadmap Generator · Powered by Groq")
