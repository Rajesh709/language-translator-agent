import redis as redis_lib
from fastapi import APIRouter, HTTPException
from app.api.schemas import (
    TranslateRequest, TranslateResponse, DetectRequest, DetectResponse,
    ChatRequest, ChatResponse, LanguagesResponse, HealthResponse, ClearSessionResponse,
)
from app.agent.translator_agent import translate, detect, chat
from app.tools.languages import LANGUAGE_NAMES
from app.memory.redis_memory import clear_session, get_redis_url
from app.utils.logger import get_logger

logger = get_logger(__name__)
router = APIRouter()


def _check_redis() -> bool:
    try:
        redis_lib.from_url(get_redis_url()).ping()
        return True
    except Exception:
        return False


@router.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(status="healthy", redis=_check_redis(), version="1.0.0")


@router.get("/languages", response_model=LanguagesResponse)
async def languages():
    return LanguagesResponse(languages=LANGUAGE_NAMES, total=len(LANGUAGE_NAMES))


@router.post("/translate", response_model=TranslateResponse)
async def translate_endpoint(request: TranslateRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    if len(request.text) > 5000:
        raise HTTPException(status_code=400, detail="Text too long. Max 5000 characters.")
    result = await translate(request.text, request.target_language, request.tone, request.session_id)
    return TranslateResponse(**result)


@router.post("/detect", response_model=DetectResponse)
async def detect_endpoint(request: DetectRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    result = await detect(request.text, request.session_id)
    return DetectResponse(**result)


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    result = await chat(request.message, request.session_id)
    return ChatResponse(**result)


@router.delete("/session/{session_id}", response_model=ClearSessionResponse)
async def clear(session_id: str):
    clear_session(session_id)
    return ClearSessionResponse(message="Session cleared", session_id=session_id)
