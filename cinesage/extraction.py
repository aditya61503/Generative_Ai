from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import PromptTemplate

st.set_page_config(page_title="Movie Info Extractor", page_icon="🎬", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0a;
    color: #f0f0f0;
}
.stApp { background: #0a0a0a; }

.header {
    text-align: center;
    padding: 2.5rem 0 0.5rem 0;
}
.header h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.5rem;
    letter-spacing: -1.5px;
    color: #f0f0f0;
    margin: 0;
}
.header p {
    color: #555;
    font-size: 0.88rem;
    font-style: italic;
    margin-top: 6px;
}

.divider {
    border: none;
    border-top: 1px solid #1e1e1e;
    margin: 1.5rem 0;
}

/* Textarea */
.stTextArea textarea {
    background: #141414 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 14px !important;
    color: #f0f0f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}
.stTextArea textarea:focus {
    border-color: #e50914 !important;
    box-shadow: 0 0 0 2px #e5091422 !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background: #e50914 !important;
    color: #ffffff !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px !important;
    font-size: 1rem !important;
    letter-spacing: 0.5px;
    margin-top: 0.5rem;
}
.stButton > button:hover {
    background: #c40812 !important;
}

/* Result card */
.result-card {
    background: #141414;
    border: 1px solid #2a2a2a;
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin-top: 1.5rem;
}
.result-title {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1rem;
    color: #e50914;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.field-row {
    display: flex;
    gap: 1rem;
    padding: 10px 0;
    border-bottom: 1px solid #1e1e1e;
    align-items: flex-start;
}
.field-row:last-child {
    border-bottom: none;
}
.field-key {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.75rem;
    color: #888;
    letter-spacing: 1px;
    text-transform: uppercase;
    min-width: 140px;
    padding-top: 2px;
}
.field-val {
    font-size: 0.95rem;
    color: #f0f0f0;
    line-height: 1.5;
}
.summary-box {
    background: #1a0a0a;
    border: 1px solid #e5091433;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-top: 1rem;
    font-size: 0.95rem;
    color: #ccc;
    line-height: 1.7;
    font-style: italic;
}
.summary-label {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.7rem;
    color: #e50914;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_model():
    return ChatMistralAI(model="mistral-small-latest", temperature=0)

model = get_model()

extraction_prompt = PromptTemplate.from_template("""
You are an expert information extractor.
When given a paragraph about a movie, extract the following fields in this exact format:

Movie Name      : <name>
Genre           : <genre>
Director        : <director>
Main Cast       : <cast as comma separated list>
Key Characters  : <character names and brief role>
Setting         : <time period and/or location>
Major Themes    : <themes as comma separated list>
Music/Score     : <composer or soundtrack info if mentioned>
Notable Aspects : <visuals, awards, cultural impact if mentioned>
Summary         : <2-3 sentence summary>

If any field is not mentioned, write "Not mentioned".
Do not add any extra text outside this format.

Paragraph:
{paragraph}
""")

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header">
    <h1>🎬 Movie Info Extractor</h1>
    <p>paste a paragraph about any movie and extract all useful information</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

paragraph = st.text_area("", placeholder="Paste your movie paragraph here...", height=180, label_visibility="collapsed")

extract = st.button("Extract Information")

if extract:
    if not paragraph.strip():
        st.warning("Please paste a paragraph first.")
    else:
        with st.spinner("Extracting..."):
            response = model.invoke(extraction_prompt.format(paragraph=paragraph))
            raw = response.content

        # parse lines into key-value
        lines = [l.strip() for l in raw.strip().split("\n") if ":" in l]
        fields = {}
        for line in lines:
            key, _, val = line.partition(":")
            fields[key.strip()] = val.strip()

        summary = fields.pop("Summary", None)

        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown('<div class="result-title">📋 Extracted Information</div>', unsafe_allow_html=True)

        for key, val in fields.items():
            st.markdown(f"""
            <div class="field-row">
                <div class="field-key">{key}</div>
                <div class="field-val">{val}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        if summary:
            st.markdown(f"""
            <div class="summary-label">📝 Summary</div>
            <div class="summary-box">{summary}</div>
            """, unsafe_allow_html=True)