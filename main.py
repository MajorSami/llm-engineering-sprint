from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Sami's LLM Engineering Sprint",
    description="100 days from Pune to the world",
    version="0.1.0",
)


class HealthResponse(BaseModel):
    status: str
    timestamp: str
    day: int
    message: str


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Day 1. Let's go."}


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(
        status="alive",
        timestamp=datetime.now(timezone.utc).isoformat(),
        day=1,
        message="Sami is building. Day 1 of 100.",
    )
