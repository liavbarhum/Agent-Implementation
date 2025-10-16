from pydantic import BaseModel, Field
from typing import List, Literal, Optional, Dict, Any

Role = Literal["system", "user", "assistant"]

class Message(BaseModel):
    role: Role
    content: str

class ChatIn(BaseModel):
    agent_id: str
    messages: List[Message] = Field(default_factory=list)
    conversation_id: Optional[str] = None  

class ChatOut(BaseModel):
    agent_id: str
    reply: str
    conversation_id: Optional[str] = None

class Agent(BaseModel):
    id: str
    name: str
    system_prompt: str
    description: Optional[str] = ""
    tools: List[str] = Field(default_factory=list)

class AgentsList(BaseModel):
    agents: List[Agent]
