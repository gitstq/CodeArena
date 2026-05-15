"""AI code mentor routes.

Provides endpoints for AI-powered code review, hint generation,
and error explanation. Falls back to rule-based analysis when
no AI API key is configured.
"""

from fastapi import APIRouter, HTTPException

from server.database import db
from server.models import (
    AIExplainRequest,
    AIExplainResponse,
    AIHintRequest,
    AIHintResponse,
    AIReviewRequest,
    AIReviewResponse,
)
from server.services.ai_service import ai_service

router = APIRouter(prefix="/api/ai", tags=["ai-mentor"])


@router.post("/review", response_model=AIReviewResponse)
async def review_code(request: AIReviewRequest) -> AIReviewResponse:
    """Review code and provide feedback.

    If an AI API key is configured, uses AI for deep analysis.
    Otherwise, falls back to rule-based static analysis.

    Args:
        request: Code review request with code, language, and optional challenge context.

    Returns:
        Review feedback including score, suggestions, and whether AI was used.
    """
    # Validate code length
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty")

    # Get challenge context if challenge_id is provided
    challenge_context = None
    if request.challenge_id:
        challenge_context = db.get_challenge_by_id(request.challenge_id)
        if challenge_context is None:
            raise HTTPException(
                status_code=404,
                detail=f"Challenge {request.challenge_id} not found",
            )

    result = await ai_service.review_code(
        code=request.code,
        language=request.language,
        challenge_id=request.challenge_id,
        challenge_context=challenge_context,
    )

    return AIReviewResponse(**result)


@router.post("/hint", response_model=AIHintResponse)
async def get_hint(request: AIHintRequest) -> AIHintResponse:
    """Get a progressive hint for a challenge.

    Hint levels range from 1 (subtle) to 3 (detailed).

    Args:
        request: Hint request with challenge_id, hint_level, and optional code.

    Returns:
        Hint text with level indicator and AI generation flag.

    Raises:
        HTTPException: 404 if challenge not found.
        HTTPException: 400 if hint_level is out of range.
    """
    # Validate hint level
    if request.hint_level < 1 or request.hint_level > 3:
        raise HTTPException(
            status_code=400,
            detail="hint_level must be between 1 and 3",
        )

    # Get challenge context
    challenge_context = db.get_challenge_by_id(request.challenge_id)
    if challenge_context is None:
        raise HTTPException(
            status_code=404,
            detail=f"Challenge {request.challenge_id} not found",
        )

    result = await ai_service.get_hint(
        challenge_id=request.challenge_id,
        hint_level=request.hint_level,
        code=request.code,
        challenge_context=challenge_context,
    )

    return AIHintResponse(**result)


@router.post("/explain", response_model=AIExplainResponse)
async def explain_error(request: AIExplainRequest) -> AIExplainResponse:
    """Explain an error in the user's code.

    Provides a human-readable explanation of what went wrong and
    how to fix it.

    Args:
        request: Error explanation request with code, language, error, and optional challenge.

    Returns:
        Error explanation with AI generation flag.
    """
    # Validate inputs
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty")
    if not request.error.strip():
        raise HTTPException(status_code=400, detail="Error message cannot be empty")

    # Get challenge context if provided
    challenge_context = None
    if request.challenge_id:
        challenge_context = db.get_challenge_by_id(request.challenge_id)

    result = await ai_service.explain_error(
        code=request.code,
        language=request.language,
        error=request.error,
        challenge_id=request.challenge_id,
        challenge_context=challenge_context,
    )

    return AIExplainResponse(**result)
