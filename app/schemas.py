"""Pydantic models for validating API requests and formatting responses."""

from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    """Data sent by React when the user asks for an idea review."""

    idea: str = Field(min_length=1, max_length=2000)
    answers: list[str] = Field(default_factory=list, max_length=2)


class ReviewResponse(BaseModel):
    """Review results returned to React or follow-up questions when needed."""

    originality: int | None = Field(default=None, ge=0, le=100)
    feasibility: int | None = Field(default=None, ge=0, le=100)
    potential: int | None = Field(default=None, ge=0, le=100)
    verdict: str | None = None
    strengths: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(default_factory=list)
    nextSteps: list[str] = Field(default_factory=list)
    followUpQuestions: list[str] = Field(default_factory=list, max_length=2)


class ImproveRequest(BaseModel):
    """Data sent by React when the user asks for a clearer version."""

    idea: str = Field(min_length=1, max_length=2000)
    review: ReviewResponse


class ImproveResponse(BaseModel):
    """Improved idea text returned to React."""

    improvedIdea: str = Field(min_length=1, max_length=2000)