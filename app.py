import streamlit as st
from groq import Groq
from datetime import datetime

st.set_page_config(
    page_title="SA Digital Marketing AI",
    page_icon="🤖",
    layout="wide"
)

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = ""

# Design
st.markdown("""
<style>
.stApp {
    background-color: #10131c;
    color: white;
}
section[data-testid="stSidebar"] {
    background-color: #171c29;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("SA MARKETING AI")
st.sidebar.caption("Your Private AI Workspace")

agent = st.sidebar.selectbox(
    "Select Agent",
    [
        "Main Marketing Agent",
        "SEO Specialist",
        "Content Writer",
        "On-Page SEO",
        "Technical SEO",
        "Competitor Analyst",
        "SMM Specialist"
    ]
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Task History"]
)

# Dashboard
st.title("SA Digital Marketing AI")
st.caption("Your AI Powered Marketing Workspace")

if page == "Dashboard":

    c1, c2, c3 = st.columns(3)

    c1.metric("System Status", "READY")
    c2.metric("Completed Tasks", len(st.session_state.history))
    c3.metric("Working Mode", "ON DEMAND")

    st.divider()

    st.subheader("AI Workspace")

    task = st.text_area(
        "Enter Your Command",
        placeholder="Example: Analyze this website and create an SEO strategy...",
        height=150
    )

    start = st.button(
        "START TASK",
        type="primary",
        use_container_width=True
    )

    if start:

        if not task.strip():
            st.warning("Please enter a task.")

        else:
            try:
                api_key = st.secrets["GROQ_API_KEY"]

                client = Groq(api_key=api_key)

                system_prompt = """
You are SA Digital Marketing AI.

You are a professional Digital Marketing Assistant.

Your expertise includes:

1. SEO
2. Keyword Research
3. Content Writing
4. On-Page SEO
5. Technical SEO
6. Competitor Analysis
7. Social Media Marketing
8. Meta Ads Strategy

Rules:

- Follow user instructions.
- Give practical answers.
- Use simple language.
- Never invent website analysis or keyword metrics.
- Clearly mention when external data is unavailable.
- Do not run background tasks.
- Only work when the user gives a command.
- Stop after completing the requested task.
"""

                with st.spinner("AI is working..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "system",
                                "content": system_prompt
                            },
                            {
                                "role": "user",
                                "content": f"""
Selected Agent: {agent}

User Task:
{task}
"""
                            }
                        ],
                        temperature=0.5,
                        max_completion_tokens=4000
                    )

                answer = response.choices[0].message.content

                st.session_state.result = answer

                st.session_state.history.append({
                    "agent": agent,
                    "task": task,
                    "result": answer,
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M")
                })

                st.success("Task Completed")

            except Exception as e:
                st.error(f"API Error: {str(e)}")

    if st.session_state.result:
        st.divider()
        st.subheader("AI Result")
        st.markdown(st.session_state.result)

elif page == "Task History":

    st.subheader("Previous Tasks")

    for item in reversed(st.session_state.history):

        with st.expander(
            f"{item['agent']} | {item['time']}"
        ):
            st.write(item["task"])
            st.markdown(item["result"])

st.divider()

st.caption(
    "SA Digital Marketing AI | Powered by Groq"
)
