from pydantic import BaseModel
from typing import List, Optional


class TranslateRequest(BaseModel):
    text: str
    target_language: str
    tone: str = "Standard"
    session_id: str = "default"


class TranslateResponse(BaseModel):
    translation: str
    session_id: str


class DetectRequest(BaseModel):
    text: str
    session_id: str = "default"


class DetectResponse(BaseModel):
    detection: str
    session_id: str


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"


class ChatResponse(BaseModel):
    response: str
    session_id: str


class LanguagesResponse(BaseModel):
    languages: List[str]
    total: int


class HealthResponse(BaseModel):
    status: str
    redis: bool
    version: str


class ClearSessionResponse(BaseModel):
    message: str
    session_id: str
