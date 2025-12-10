import streamlit as st
from chatbot.engine import get_response, load_intents
import os, json

# Compatibility wrapper for Streamlit rerun API across versions
def safe_rerun():
    try:
        # preferred API (older/newer may have this)
        st.experimental_rerun()
    except AttributeError:
        try:
            # newer Streamlit may require raising RerunException
            from streamlit.runtime.scriptrunner.script_runner import RerunException
            raise RerunException()
        except Exception:
            # fallback: stop execution (user can refresh)
            try:
                st.stop()
            except Exception:
                pass

st.set_page_config(page_title="AI Chat Assistant", layout="centered")

st.title("AI Chat Assistant (Streamlit)")
st.markdown("Demo chatbot — pattern matching using `intents.json`. Type a message and press Send.")

if "history" not in st.session_state:
    st.session_state.history = []

intents_path = os.path.join(os.path.dirname(__file__), "intents.json")
if not os.path.exists(intents_path):
    # if not found, try project root
    intents_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "intents.json")
intents = load_intents(intents_path)

with st.sidebar:
    st.header("Controls")
    if st.button("Clear chat"):
        st.session_state.history = []
    st.markdown("**Sample inputs**")
    for s in ["hello", "tell me a joke", "i am sad", "what is ai"]:
        if st.button(s):
            st.session_state.history.append(("You", s))
            st.session_state.history.append(("Bot", get_response(s, intents)))

st.write("---")
col1, col2 = st.columns([4,1])
with col1:
    user_input = st.text_input("You:", key="input")
with col2:
    if st.button("Send"):
        if user_input:
            st.session_state.history.append(("You", user_input))
            reply = get_response(user_input, intents)
            st.session_state.history.append(("Bot", reply))
            safe_rerun()

for who, text in st.session_state.history:
    if who == "You":
        st.markdown(f"<div style='text-align:right;background:#0ea5e9;padding:8px;border-radius:8px;color:#042'>{text}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='text-align:left;background:#1f2937;padding:8px;border-radius:8px;color:#dff7ff'>{text}</div>", unsafe_allow_html=True)

st.write("")
st.markdown("**Intents loaded:**")
st.write([it["tag"] for it in intents.get("intents", [])])
