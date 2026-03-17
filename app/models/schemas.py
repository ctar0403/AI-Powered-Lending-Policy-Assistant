from pydantic import BaseModel
from typing import Optional

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[str] = []
    token_usage: Optional[dict] = None

class UploadResponse(BaseModel):
    message: str
    filename: str
    chunks_created: int
