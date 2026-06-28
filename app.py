import streamlit as st
from utils import get_response

st.set_page_config(
    page_title="AssistIQ",
    page_icon="🤖",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>

/* ---------- Main Background ---------- */
.stApp{
    background: linear-gradient(135deg,#dbeafe,#bfdbfe,#93c5fd);
}

/* ---------- Header ---------- */
.main-title{
    text-align:center;
    font-size:44px;
    font-weight:bold;
    color:#1e3a8a;
}

.sub-title{
    text-align:center;
    color:#334155;
    margin-bottom:30px;
    font-size:18px;
}

/* ---------- Chat Cards ---------- */
[data-testid="stChatMessage"]{
    background:#ffffff;
    border-radius:18px;
    padding:15px;
    margin:12px 0;
    box-shadow:0 4px 12px rgba(0,0,0,0.15);
    border:none;
}

/* Make chat text black */
[data-testid="stChatMessage"] *{
    color:#111827 !important;
}

/* ---------- Chat Input ---------- */
.stChatInput input{
    background:#ffffff !important;
    color:#111827 !important;
    border:2px solid #60a5fa !important;
    border-radius:30px !important;
}

.stChatInput input::placeholder{
    color:#64748b !important;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"]{
    background:#1e3a8a;
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* ---------- Buttons ---------- */
.stButton>button{
    width:100%;
    border-radius:12px;
    background:#2563eb;
    color:white;
    border:none;
    height:45px;
    font-size:16px;
}

.stButton>button:hover{
    background:#1d4ed8;
}

/* ---------- Spinner ---------- */
.stSpinner{
    color:#2563eb;
}

</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("<h1 class='main-title'>🤖 AssistIQ</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='sub-title'>Powered by OpenAI </p>",
    unsafe_allow_html=True
)

# ---------- Session ----------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------- Display Messages ----------
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

# ---------- User Input ----------
user_input = st.chat_input("💬 Ask me anything...")

if user_input:

    st.session_state.chat_history.append(("user", user_input))

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.spinner("Thinking... 🤖"):
        response = get_response(user_input)

    st.session_state.chat_history.append(("assistant", response))

    with st.chat_message("assistant"):
        st.markdown(response)

# ---------- Sidebar ----------
with st.sidebar:

    st.title("⚙️ Settings")

    st.markdown("---")

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")

    st.markdown("### 🚀 Tech Stack")
    st.write("✔ Streamlit")
    st.write("✔ LangChain")
    st.write("✔ OpenAI GPT")

    st.markdown("---")

    st.info("Developed using Python ❤️")