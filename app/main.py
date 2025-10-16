from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uuid

from .models import ChatIn, ChatOut, Message, AgentsList
from .storage import get_agents, get_conversation, save_conversation
from .llm_providers import chat_with_ollama

app = FastAPI(title="Gems-like Agent Server", version="0.1.0")

# CORS (for local Streamlit)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/agents", response_model=AgentsList)
async def list_agents():
    agents = get_agents().values()
    return {"agents": list(agents)}

@app.post("/chat", response_model=ChatOut)
async def chat(body: ChatIn):
    agents = get_agents()
    agent = agents.get(body.agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="agent not found")

    # conversation id
    conv_id = body.conversation_id or str(uuid.uuid4())

    # Conversation history for this chat
    history = get_conversation(conv_id)

    # System message from agent + conversation history + new user messages
    sys_msg = Message(role="system", content=agent.system_prompt)
    messages = [sys_msg] + history + body.messages

    # Call (Ollama)
    try:
        reply_text = await chat_with_ollama([m.model_dump() for m in messages])
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM error: {e}")

    # Update history
    new_history = (history + body.messages + [Message(role="assistant", content=reply_text)])
    save_conversation(conv_id, new_history)

    return ChatOut(agent_id=body.agent_id, reply=reply_text, conversation_id=conv_id)
