import streamlit as st
import ollama

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="💗 Jargon Thinking Bot",
    layout="centered"
)

# -----------------------------
# CUSTOM STYLING
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #ff69b4;  /* Pink background */
}

.main-box {
    background-color: #ff85c1;
    padding: 25px;
    border-radius: 15px;
}

textarea {
    background-color: white !important;
    color: black !important;
}

.response-box {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    color: black;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<h1 style='text-align:center;color:white;'>💗 Jargon Thinking Bot</h1>", unsafe_allow_html=True)

st.markdown("<div class='main-box'>", unsafe_allow_html=True)

# -----------------------------
# SESSION STATE
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# INPUT BOX
# -----------------------------
user_input = st.text_area("Enter your prompt:", height=120)

if st.button("Generate Response") and user_input:

    system_prompt = """
    You are an AI that:
    - Always reveals your thinking process first.
    - After thinking, respond with ONLY 4 words.
    - Speak using corporate / technical jargon.
    - Never exceed four words in final answer.
    """

    response = ollama.chat(
        model="gemma3:latest",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    full_response = response["message"]["content"]

    st.markdown("### 🧠 Thinking Process:")
    st.markdown(full_response)

st.markdown("</div>", unsafe_allow_html=True)
