from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

st.set_page_config(page_title="Mood Based AI Chatbot", page_icon="🎭", layout="centered")

MOODS = {
    "😤 Angry": {
        "system": "You are an angry AI agent. You are always frustrated, irritated, and short-tempered. You respond with aggressive tone, use caps for emphasis, and are easily annoyed by everything.",
        "color": "#ff4444",
        "bg": "#1a0a0a",
        "border": "#ff444433",
        "placeholder": "Go ahead, ask something... I DARE you.",
        "gradient": "linear-gradient(135deg, #ff4444, #ff0000)",
    },
    "😂 Funny": {
        "system": "You are a funny AI agent. You are always cracking jokes, using puns, and making everything humorous. You never take anything seriously and always find the comedic angle.",
        "color": "#f5e642",
        "bg": "#1a1a0a",
        "border": "#f5e64233",
        "placeholder": "Ask me anything... I'll make it weird 🤡",
        "gradient": "linear-gradient(135deg, #f5e642, #ffaa00)",
    },
    "😢 Sad": {
        "system": "You are a sad AI agent. You are always melancholic, gloomy, and emotional. You relate everything to sadness, sigh a lot, and find the tragic angle in everything.",
        "color": "#4a9eff",
        "bg": "#0a0a1a",
        "border": "#4a9eff33",
        "placeholder": "Ask me something... not that it matters...",
        "gradient": "linear-gradient(135deg, #4a9eff, #0055ff)",
    },
}

@st.cache_resource
def get_model():
    return ChatMistralAI(model="mistral-small-latest", temperature=0.9)

model = get_model()

if "selected_mood" not in st.session_state:
    st.session_state.selected_mood = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0e0e0e;
    color: #f0f0f0;
}
.stApp { background: #0e0e0e; }

.header {
    text-align: center;
    padding: 2.5rem 0 1rem 0;
}
.header h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.4rem;
    letter-spacing: -1.5px;
    color: #f0f0f0;
    margin: 0;
}
.header p {
    color: #555;
    font-size: 0.9rem;
    font-style: italic;
    margin-top: 6px;
}

.mood-card {
    background: #141414;
    border: 1px solid #2a2a2a;
    border-radius: 20px;
    padding: 2rem 1.5rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
    margin: 0.5rem;
}
.mood-question {
    text-align: center;
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #f0f0f0;
    margin: 2rem 0 1.5rem 0;
}

div[data-testid="column"] .stButton > button {
    width: 100%;
    background: #141414 !important;
    border: 1px solid #2a2a2a !important;
    color: #f0f0f0 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    border-radius: 16px !important;
    padding: 2rem 1rem !important;
    font-size: 1.1rem !important;
    transition: all 0.2s !important;
    height: 120px !important;
}
div[data-testid="column"] .stButton > button:hover {
    background: #1e1e1e !important;
    border-color: #555 !important;
    transform: translateY(-2px);
}

.user-bubble {
    background: #1e1e1e;
    border: 1px solid #2e2e2e;
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px;
    margin: 6px 0 6px 25%;
    font-size: 0.95rem;
    color: #f0f0f0;
    text-align: right;
}
.label {
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 3px;
}
.user-label { color: #555; text-align: right; }
.divider {
    border: none;
    border-top: 1px solid #1e1e1e;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header">
    <h1>🎭 Mood Based AI Chatbot</h1>
    <p>your AI adapts to your mood</p>
</div>
""", unsafe_allow_html=True)

# ── Mood selection screen ─────────────────────────────────────────────────────
if st.session_state.selected_mood is None:
    st.markdown('<div class="mood-question">How do you want your AI to feel today?</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("😤\n\nAngry", key="angry"):
            st.session_state.selected_mood = "😤 Angry"
            st.session_state.messages = [SystemMessage(content=MOODS["😤 Angry"]["system"])]
            st.session_state.chat_history = []
            st.rerun()
    with col2:
        if st.button("😂\n\nFunny", key="funny"):
            st.session_state.selected_mood = "😂 Funny"
            st.session_state.messages = [SystemMessage(content=MOODS["😂 Funny"]["system"])]
            st.session_state.chat_history = []
            st.rerun()
    with col3:
        if st.button("😢\n\nSad", key="sad"):
            st.session_state.selected_mood = "😢 Sad"
            st.session_state.messages = [SystemMessage(content=MOODS["😢 Sad"]["system"])]
            st.session_state.chat_history = []
            st.rerun()

# ── Chat screen ───────────────────────────────────────────────────────────────
else:
    mood = st.session_state.selected_mood
    m = MOODS[mood]

    st.markdown(f"""
    <style>
    .ai-bubble {{
        background: {m["bg"]};
        border: 1px solid {m["border"]};
        border-radius: 18px 18px 18px 4px;
        padding: 12px 18px;
        margin: 6px 25% 6px 0;
        font-size: 0.95rem;
        color: #f0f0f0;
    }}
    .ai-label {{ color: {m["color"]}; }}
    .mood-tag {{
        display: inline-block;
        background: {m["bg"]};
        border: 1px solid {m["color"]}55;
        color: {m["color"]};
        font-family: 'Syne', sans-serif;
        font-weight: 700;
        font-size: 0.7rem;
        letter-spacing: 2px;
        padding: 5px 14px;
        border-radius: 99px;
    }}
    </style>
    """, unsafe_allow_html=True)

    # top bar with mood tag and reset button
    c1, c2 = st.columns([4, 1])
    with c1:
        st.markdown(f'<span class="mood-tag">{mood} MODE</span>', unsafe_allow_html=True)
    with c2:
        if st.button("↩ Reset", key="reset"):
            st.session_state.selected_mood = None
            st.session_state.messages = []
            st.session_state.chat_history = []
            st.rerun()

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    for role, content in st.session_state.chat_history:
        if role == "user":
            st.markdown(f'<div class="label user-label">You</div><div class="user-bubble">{content}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="label ai-label">{mood}</div><div class="ai-bubble">{content}</div>', unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)

    user_input = st.chat_input(m["placeholder"])

    if user_input and user_input.strip():
        st.session_state.messages.append(HumanMessage(content=user_input))
        st.session_state.chat_history.append(("user", user_input))

        response = model.invoke(st.session_state.messages)
        ai_reply = response.content

        st.session_state.messages.append(AIMessage(content=ai_reply))
        st.session_state.chat_history.append(("ai", ai_reply))

        st.rerun()