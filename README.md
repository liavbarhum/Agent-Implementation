# IntelliVerse Agent Platform

An AI-based conversational agent server inspired by **Gemini Gems**, built with **FastAPI** and **Streamlit**.  
This project was developed as part of the **IntelliVerse internship assignment** (Option 1).

---

## 🚀 Overview

The system allows creating and interacting with multiple AI agents, each with a custom role and description.  
It combines a **Python backend (FastAPI)** for logic and a **Streamlit UI** for chat interaction.

---

## 🧠 Architecture

```
📁 project/
├── app.py              # Streamlit UI – chat interface with selectable agents
├── main.py             # FastAPI backend – handles model requests and responses
├── models.py           # Pydantic models for request/response structures
├── llm_providers.py    # Unified LLM connector for model calls (OpenAI-like structure)
├── storage.py          # JSON-based agent persistence layer
├── agents.json         # Predefined agents and their system prompts
├── requirements.txt    # All dependencies for local setup
└── .env (optional)     # For API keys or custom model settings
```

---

## 🧩 Features

- 🗣️ **Multiple agent support** – defined dynamically from `agents.json`
- ⚙️ **Backend with FastAPI** – lightweight API for conversation management
- 🧑‍💻 **Frontend with Streamlit** – simple chat interface for local testing
- 🧠 **LLM abstraction layer** – easy integration with open or hosted LLMs
- 💾 **Persistent storage** – agents and configurations stored in JSON
- 🔄 **Extensible design** – easily add new LLM providers or agent types

---

## 🧱 Installation & Run

### 1. Clone the repository
```bash
git clone <your_repo_url>
cd InteliVerse
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
# or
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the FastAPI backend
```bash
uvicorn main:app --reload
```

### 5. Run the Streamlit UI
```bash
streamlit run app.py
```

Now you can chat with your AI agents locally at:
- **Backend:** http://127.0.0.1:8000  
- **Frontend:** http://localhost:8501

---

## 📂 agents.json example

```json
[
  {
    "id": "travel_planner",
    "name": "Travel Planner",
    "system_prompt": "You are a concise travel-planning expert. Give short, structured answers with bullets when helpful.",
    "description": "Plans trips and itineraries worldwide",
    "tools": []
  },
  {
    "id": "foodie_guide",
    "name": "Foodie Guide",
    "system_prompt": "You recommend local cuisine with price tiers, dietary notes, and must-try items.",
    "description": "Finds the best local food with budgets",
    "tools": []
  },
  {
    "id": "concise_dev",
    "name": "Concise Dev Assistant",
    "system_prompt": "You are a senior software engineer. Be brief, accurate, and provide minimal but working code snippets.",
    "description": "Short, practical coding help",
    "tools": []
  }
]
```

---

## 🧰 Technologies

| Component | Technology |
|------------|-------------|
| Backend | **FastAPI** |
| Frontend | **Streamlit** |
| Data Models | **Pydantic** |
| Networking | **httpx** |
| Storage | **JSON File (agents.json)** |
| Environment | **python-dotenv** |

---

