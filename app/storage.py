import json
from typing import Dict, List
from pathlib import Path
from .models import Agent, AgentsList, Message

DATA_PATH = Path(__file__).resolve().parents[1] / "data"
AGENTS_FILE = DATA_PATH / "agents.json"

# Load agents from file + short-term memory dictionary for conversations
_AGENTS: Dict[str, Agent] = {}
_CONVERSATIONS: Dict[str, List[Message]] = {}  # לפי conversation_id

def load_agents() -> Dict[str, Agent]:
    global _AGENTS
    with open(AGENTS_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)
    _AGENTS = {a["id"]: Agent(**a) for a in raw}
    return _AGENTS

def get_agents() -> Dict[str, Agent]:
    if not _AGENTS:
        load_agents()
    return _AGENTS

def get_conversation(conv_id: str) -> List[Message]:
    return _CONVERSATIONS.get(conv_id, [])

def save_conversation(conv_id: str, messages: List[Message]) -> None:
    _CONVERSATIONS[conv_id] = messages[-8:]  # Keep only the last 8 messages for short-term memory
