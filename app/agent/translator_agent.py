from typing import Optional, Dict
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from app.config import get_settings
from app.agent.prompts import SYSTEM_PROMPT
from app.tools.translator_tools import (
    translate_text, detect_language,
    get_supported_languages, explain_translation, transliterate_text,
)
from app.memory.redis_memory import get_session_history
from app.utils.logger import get_logger

logger = get_logger(__name__)

_agent: Optional[object] = None


def get_agent():
    global _agent
    if _agent is None:
        s = get_settings()
        llm = ChatOpenAI(
            model=s.openai_model,
            api_key=s.openai_api_key,
            temperature=0.2,
        )
        tools = [translate_text, detect_language, get_supported_languages,
                 explain_translation, transliterate_text]
        _agent = create_react_agent(
            model=llm,
            tools=tools,
            checkpointer=MemorySaver(),
            prompt=SYSTEM_PROMPT,
        )
        logger.info("translator_agent_initialized", model=s.openai_model)
    return _agent


async def translate(
    text: str,
    target_language: str,
    tone: str,
    session_id: str,
) -> Dict:
    agent = get_agent()
    history = get_session_history(session_id)
    past = history.messages

    messages = []
    for msg in past[-10:]:
        if isinstance(msg, HumanMessage):
            messages.append({"role": "user", "content": msg.content})
        elif isinstance(msg, AIMessage):
            messages.append({"role": "assistant", "content": msg.content})

    user_msg = f'Translate the following text to {target_language} using a {tone} tone:\n\n"{text}"'
    messages.append({"role": "user", "content": user_msg})

    config = {"configurable": {"thread_id": session_id}}
    result = await agent.ainvoke({"messages": messages}, config=config)
    response = result["messages"][-1].content

    history.add_user_message(user_msg)
    history.add_ai_message(response)

    return {"translation": response, "session_id": session_id}


async def detect(text: str, session_id: str) -> Dict:
    agent = get_agent()
    history = get_session_history(session_id)

    user_msg = f"Detect the language of this text: \"{text[:500]}\""
    messages = [{"role": "user", "content": user_msg}]

    config = {"configurable": {"thread_id": session_id}}
    result = await agent.ainvoke({"messages": messages}, config=config)
    response = result["messages"][-1].content

    history.add_user_message(user_msg)
    history.add_ai_message(response)

    return {"detection": response, "session_id": session_id}


async def chat(message: str, session_id: str) -> Dict:
    agent = get_agent()
    history = get_session_history(session_id)
    past = history.messages

    messages = []
    for msg in past[-10:]:
        if isinstance(msg, HumanMessage):
            messages.append({"role": "user", "content": msg.content})
        elif isinstance(msg, AIMessage):
            messages.append({"role": "assistant", "content": msg.content})

    messages.append({"role": "user", "content": message})
    config = {"configurable": {"thread_id": session_id}}
    result = await agent.ainvoke({"messages": messages}, config=config)
    response = result["messages"][-1].content

    history.add_user_message(message)
    history.add_ai_message(response)

    return {"response": response, "session_id": session_id}


async def close_agent():
    logger.info("translator_agent_shutdown")
