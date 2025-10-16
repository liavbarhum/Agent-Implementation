import os
import httpx
from typing import List, Dict

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")

async def chat_with_ollama(messages: List[Dict[str, str]]) -> str:
    """
    messages: [{"role":"system/user/assistant", "content":"..."}]
    """
    url = f"{OLLAMA_URL}/api/chat"
    payload = {"model": OLLAMA_MODEL, "messages": messages, "stream": False}
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        data = r.json()
        # Ollama format returns a single message at the end
        return data["message"]["content"]
