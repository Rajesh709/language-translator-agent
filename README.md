# 🌐 Language Translator AI Agent

> Translate text between 70+ languages with cultural context, tone control & pronunciation guides

Built with **LangGraph + GPT-4o-mini + FastAPI + Streamlit**

---

## ✨ Features

- 🌍 **70+ languages** — Asian, European, Middle East, African
- 🎨 **6 tone modes** — Standard, Formal, Casual, Technical, Literary, Simple
- 🔍 **Auto language detection** — paste any text, AI identifies the language
- 🔤 **Transliteration** — pronunciation guides for Hindi, Japanese, Arabic, etc.
- 💬 **Chat mode** — ask anything about languages, grammar, culture
- 🧠 **Context-aware** — understands idioms, not word-by-word robotic translation
- 📥 **Download translations** as text file
- 🔁 **Session memory** — remembers conversation context (Redis)

---

## 🏗️ Architecture

```
User Input (text + target language + tone)
        ↓
LangGraph ReAct Agent (GPT-4o-mini)
        ↓
Calls Tools:
  ├── translate_text        → context-aware translation
  ├── detect_language       → identify source language
  ├── transliterate_text    → pronunciation guide
  ├── explain_translation   → grammar & cultural notes
  └── get_supported_languages → list available languages
        ↓
Structured response with translation + notes
        ↓
Streamlit UI displays result
```

---

## 📁 Project Structure

```
Language Translator Agent/
├── app/
│   ├── agent/
│   │   ├── translator_agent.py   # LangGraph ReAct agent
│   │   └── prompts.py            # LinguaAI system prompt
│   ├── tools/
│   │   ├── translator_tools.py   # 5 translation tools
│   │   └── languages.py          # 70+ language registry
│   ├── api/
│   │   ├── routes.py             # /translate, /detect, /chat, /languages
│   │   └── schemas.py            # Pydantic models
│   ├── memory/
│   │   └── redis_memory.py       # Redis session memory
│   └── main.py                   # FastAPI entry point
├── streamlit_app.py              # 3-tab chat UI
├── docker/Dockerfile.api
└── requirements.txt
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/Rajesh709/language-translator-agent.git
cd language-translator-agent
python3.11 -m venv myenv && source myenv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your OPENAI_API_KEY

# Start Redis
brew services start redis

# Run backend
uvicorn app.main:app --port 8004 --reload

# Run frontend
streamlit run streamlit_app.py --server.port 8504
```

Open: **http://localhost:8504**

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/health` | Health check |
| GET | `/api/v1/languages` | List all 70+ languages |
| POST | `/api/v1/translate` | Translate text |
| POST | `/api/v1/detect` | Detect language |
| POST | `/api/v1/chat` | Ask LinguaAI |
| DELETE | `/api/v1/session/{id}` | Clear chat history |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| AI Agent | LangGraph + GPT-4o-mini |
| Backend | FastAPI |
| Frontend | Streamlit |
| Memory | Redis |
| Language | Python 3.11 |

---

## 🌏 Supported Language Families

| Region | Count | Examples |
|--------|-------|---------|
| 🌏 Asian | 21 | Hindi, Tamil, Japanese, Korean, Chinese, Arabic |
| 🌍 European | 36 | French, German, Spanish, Italian, Russian, Greek |
| 🌎 Middle East & African | 16 | Arabic, Hebrew, Persian, Turkish, Swahili |
