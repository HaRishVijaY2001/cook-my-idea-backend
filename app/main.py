# """Create the FastAPI application and expose routes used by the React frontend."""

# import os
# import logging

# from fastapi import FastAPI, HTTPException
# from starlette.middleware.cors import CORSMiddleware

# from app.config import settings
# from app.llm_service import create_idea_review, create_improved_idea
# from app.schemas import (
#     ImproveRequest,
#     ImproveResponse,
#     ReviewRequest,
#     ReviewResponse,
# )

# logger = logging.getLogger(__name__)

# api_key = os.getenv("GROQ_API_KEY")
# if not api_key:
#     raise RuntimeError("GROQ_API_KEY is not set")

# app = FastAPI(
#     title="BrightIdea API",
#     description="Constructive, subjective feedback for project ideas.",
#     version="1.0.0",
# )

# # Allow the local React/Vite app to make requests during development.
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=[settings.frontend_origin],
#     allow_credentials=True,
#     allow_methods=["GET", "POST"],
#     allow_headers=["*"],
# )


# @app.get("/api/health")
# async def health_check() -> dict[str, str]:
#     """Return a simple status response to confirm that the API is running."""

#     return {"status": "ok"}


# @app.post("/api/review", response_model=ReviewResponse)
# async def review_idea(request: ReviewRequest) -> ReviewResponse:
#     """Review an idea or return focused follow-up questions when details are missing."""

#     if not request.idea.strip():
#         raise HTTPException(status_code=422, detail="Please enter an idea.")

#     try:
#         result = await create_idea_review(request.idea, request.answers)
#         return ReviewResponse.model_validate(result)
#     except ValueError as error:
#         raise HTTPException(status_code=502, detail=str(error)) from error
#     except Exception as error:
#         raise HTTPException(
#             status_code=502,
#             detail="The AI provider could not complete the review. Please try again.",
#         ) from error


# @app.post("/api/improve", response_model=ImproveResponse)
# async def improve_idea(request: ImproveRequest) -> ImproveResponse:
#     """Return a clearer version of the idea while preserving its original intent."""

#     if not request.idea.strip():
#         raise HTTPException(status_code=422, detail="Please enter an idea.")

#     try:
#         review_data = request.review.model_dump()
#         result = await create_improved_idea(request.idea, review_data)
#         return ImproveResponse.model_validate(result)
#     except ValueError as error:
#         raise HTTPException(status_code=502, detail=str(error)) from error
#     except Exception as error:
#         raise HTTPException(
#             status_code=502,
#             detail="The AI provider could not improve the idea. Please try again.",
#         ) from error

"""Create the FastAPI application and expose routes used by the React frontend."""

import logging
import os

from fastapi import FastAPI, HTTPException
from starlette.middleware.cors import CORSMiddleware

from app.config import settings
from app.llm_service import create_idea_review, create_improved_idea
from app.schemas import (
    ImproveRequest,
    ImproveResponse,
    ReviewRequest,
    ReviewResponse,
)

logger = logging.getLogger(__name__)

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ_API_KEY is not set")

app = FastAPI(
    title="BrightIdea API",
    description="Constructive, subjective feedback for project ideas.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health_check() -> dict[str, str]:
    """Return a simple status response to confirm that the API is running."""
    return {"status": "ok"}


@app.post("/api/review", response_model=ReviewResponse)
async def review_idea(request: ReviewRequest) -> ReviewResponse:
    """Review an idea or return focused follow-up questions when details are missing."""
    if not request.idea.strip():
        raise HTTPException(status_code=422, detail="Please enter an idea.")

    try:
        result = await create_idea_review(request.idea, request.answers)
        return ReviewResponse.model_validate(result)
    except ValueError as error:
        logger.exception("Review request failed with a ValueError")
        raise HTTPException(status_code=502, detail=str(error)) from error
    except Exception as error:
        logger.exception("Unexpected error while reviewing idea")
        raise HTTPException(
            status_code=502,
            detail="The AI provider could not complete the review. Please try again.",
        ) from error


@app.post("/api/improve", response_model=ImproveResponse)
async def improve_idea(request: ImproveRequest) -> ImproveResponse:
    """Return a clearer version of the idea while preserving its original intent."""
    if not request.idea.strip():
        raise HTTPException(status_code=422, detail="Please enter an idea.")

    try:
        review_data = request.review.model_dump()
        result = await create_improved_idea(request.idea, review_data)
        return ImproveResponse.model_validate(result)
    except ValueError as error:
        logger.exception("Improve request failed with a ValueError")
        raise HTTPException(status_code=502, detail=str(error)) from error
    except Exception as error:
        logger.exception("Unexpected error while improving idea")
        raise HTTPException(
            status_code=502,
            detail="The AI provider could not improve the idea. Please try again.",
        ) from error        
        
        