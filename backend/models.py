from typing import List, Optional

from pydantic import BaseModel, Field


class LinkedInRequest(BaseModel):
    brand_name: str
    brand_description: Optional[str] = None
    topic: str
    audience: str
    tone: str = "professional"
    key_message: str
    call_to_action: Optional[str] = None
    keywords: List[str] = []
    max_words: int = Field(default=180, ge=50, le=500)
    minimum_confidence: float = Field(default=0.80, ge=0.0, le=1.0)
    dry_run: bool = True


class LinkedInResponse(BaseModel):
    workflow_id: str
    ideas: List[str]
    draft: str
    hashtags: List[str]
    confidence: float
    confidence_label: str
    review_notes: str
    status: str
    retry_count: int = 0
    error: Optional[str] = None
