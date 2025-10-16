import streamlit as st
import httpx
import json
from pathlib import Path

API_URL = st.secrets.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Gems-like Agents", page_icon="💎")
st.title("💎 Gems-like Agents")

# Load agents from the server
@st.cache_data(ttl=30)
def fetch_agents():
    with httpx.Client(timeout=10) as c:
        r = c.get(f"{API_URL}/agents")
        r.raise_for_status()
        return r.json()["agents"]

agents = fetch_agents()
name_to_id = {a["name"]: a["id"] for a in agents}
choice = st.selectbox("Choose an agent", list(name_to_id.keys()))
agent_id = name_to_id[choice]

# Conversation state
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None
if "chat" not in st.session_state:
    st.session_state.chat = []

# Conversation history
for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_msg = st.chat_input("Type your message...")
if user_msg:
    st.session_state.chat.append({"role":"user","content":user_msg})
    payload = {
        "agent_id": agent_id,
        "messages": [{"role": x["role"], "content": x["content"]} for x in st.session_state.chat if x["role"] != "system"],
        "conversation_id": st.session_state.conversation_id
    }
    with st.spinner("Thinking..."):
        with httpx.Client(timeout=120) as c:
            r = c.post(f"{API_URL}/chat", json=payload)
            r.raise_for_status()
            data = r.json()
    reply = data["reply"]
    st.session_state.conversation_id = data.get("conversation_id")
    st.session_state.chat.append({"role":"assistant","content":reply})
    st.rerun()

st.divider()
if st.button("🔁 New conversation"):
    st.session_state.conversation_id = None
    st.session_state.chat = []
    st.success("Started a new conversation.")
