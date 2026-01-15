import streamlit as st
from BioMentorAI import get_response

# ---------- Page Config ----------
st.set_page_config(
    page_title="BioMentorAI",
    layout="centered"
)

# ---------- Dark Theme + Hovering DNA ----------
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: #e5e7eb;
}

/* Input */
input[type="text"] {
    background-color: #1f2937 !important;
    color: #e5e7eb !important;
    caret-color: #22d3ee !important;
    border-radius: 8px;
    border: 1px solid #374151;
}

/* Button */
button {
    background-color: #1f2937 !important;
    color: #e5e7eb !important;
    border-radius: 8px;
    border: 1px solid #374151 !important;
}

button:hover {
    border-color: #22d3ee !important;
}

/* Chat cards */
.chat-card {
    background-color: #111827;
    padding: 14px;
    border-radius: 10px;
    margin-bottom: 12px;
    border: 1px solid #1f2937;
}

.role-user {
    color: #60a5fa;
    font-weight: 600;
}

.role-bot {
    color: #34d399;
    font-weight: 600;
}

/* Floating DNA background */
.dna {
    position: fixed;
    font-size: 32px;
    opacity: 0.08;
    animation: float 14s linear infinite;
    z-index: 0;
    pointer-events: none;
}

.dna:nth-child(1) { left: 6%; animation-delay: 0s; }
.dna:nth-child(2) { left: 92%; animation-delay: 5s; }
.dna:nth-child(3) { left: 50%; animation-delay: 10s; }

@keyframes float {
    0% { top: 110%; }
    100% { top: -10%; }
}
</style>

<div class="dna">🧬</div>
<div class="dna">🧬</div>
<div class="dna">🧬</div>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.title("🧬 BioMentorAI")
st.caption("A biotechnology-focused AI assistant")

# ---------- Session State ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- Input Form ----------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input(
        label="",
        placeholder="Ask about CRISPR, molecular biology, bioprocessing, genetics…"
    )
    submitted = st.form_submit_button("Ask BioMentor")

# ---------- Handle Interaction ----------
if submitted and user_input.strip():
    st.session_state.messages.append(("User", user_input))
    reply = get_response(st.session_state.messages)
    st.session_state.messages.append(("BioMentorAI", reply))

# ---------- Display Conversation ----------
for role, message in st.session_state.messages:
    role_class = "role-user" if role == "User" else "role-bot"
    st.markdown(
        f"""
        <div class="chat-card">
            <span class="{role_class}">{role}:</span><br>
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------- Soft Auto-scroll (Streamlit-safe) ----------
st.markdown(
    """
    <script>
    window.scrollTo(0, document.body.scrollHeight);
    </script>
    """,
    unsafe_allow_html=True
)
