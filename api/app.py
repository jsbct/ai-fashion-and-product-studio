from enum import Enum
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field


class GenerationMode(str, Enum):
    product_to_model = "product_to_model"
    lifestyle_with_model = "lifestyle_with_model"
    product_staging = "product_staging"
    ai_edit = "ai_edit"
    image_to_video = "image_to_video"


class GenerationSettings(BaseModel):
    aspect_ratio: Literal["1:1", "3:4", "4:5", "9:16", "16:9"] = "4:5"
    resolution: Literal["1k", "2k", "4k"] = "2k"
    shots: int = Field(default=1, ge=1, le=4)


class GenerationRequest(BaseModel):
    mode: GenerationMode
    asset_ids: list[str] = Field(min_length=1, max_length=8)
    prompt: str | None = Field(default=None, max_length=500)
    settings: GenerationSettings = Field(default_factory=GenerationSettings)


class GenerationResponse(BaseModel):
    id: str
    status: Literal["queued"]
    mode: GenerationMode
    estimated_seconds: int


app = FastAPI(
    title="AI Fashion Product Studio Mock API",
    description="Public mock of the private generation API shape.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/generations", response_model=GenerationResponse)
def create_generation(payload: GenerationRequest) -> GenerationResponse:
    estimate_by_mode = {
        GenerationMode.product_to_model: 35,
        GenerationMode.lifestyle_with_model: 45,
        GenerationMode.product_staging: 25,
        GenerationMode.ai_edit: 15,
        GenerationMode.image_to_video: 180,
    }

    return GenerationResponse(
        id=f"gen_{uuid4().hex[:12]}",
        status="queued",
        mode=payload.mode,
        estimated_seconds=estimate_by_mode[payload.mode],
    )
