from pydantic import BaseModel, Field
from typing import List, Optional


class SyncLyricsRequest(BaseModel):
    audio_url: str = Field(..., description="S3 presigned URL to vocal audio file")
    language: Optional[str] = Field(default=None, description="Language code: en, ru, fr, it, es, pt, jp, pl")


class WordTimestamp(BaseModel):
    word: str
    start: float
    end: float
    confidence: Optional[float] = None


class LyricLine(BaseModel):
    start: float
    end: float
    text: str
    words: List[WordTimestamp]


class SyncLyricsResponse(BaseModel):
    language: Optional[str]
    duration: Optional[float]
    lines: List[LyricLine]