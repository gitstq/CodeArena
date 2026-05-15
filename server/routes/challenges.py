"""Challenge CRUD and listing routes.

Provides endpoints for listing, retrieving, creating challenges,
listing categories, and getting challenge statistics.
"""

from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query

from server.database import db
from server.models import (
    ChallengeCreate,
    ChallengeListItem,
    ChallengeResponse,
    ChallengeStats,
    MessageResponse,
)

router = APIRouter(prefix="/api/challenges", tags=["challenges"])


@router.get("", response_model=List[ChallengeListItem])
def list_challenges(
    difficulty: Optional[str] = Query(None, description="Filter by difficulty: easy, medium, hard"),
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search by title"),
    limit: int = Query(100, ge=1, le=500, description="Maximum results"),
    offset: int = Query(0, ge=0, description="Results to skip"),
) -> List[ChallengeListItem]:
    """List all challenges with optional filtering.

    Args:
        difficulty: Filter by difficulty level.
        category: Filter by category name.
        search: Search term for title.
        limit: Maximum number of results.
        offset: Number of results to skip.

    Returns:
        List of challenge summaries.
    """
    challenges = db.get_challenges(
        difficulty=difficulty,
        category=category,
        search=search,
        limit=limit,
        offset=offset,
    )

    return [
        ChallengeListItem(
            id=c["id"],
            title=c["title"],
            difficulty=c["difficulty"],
            category=c["category"],
        )
        for c in challenges
    ]


@router.get("/categories", response_model=List[str])
def list_categories() -> List[str]:
    """List all available challenge categories.

    Returns:
        Sorted list of unique category names.
    """
    return db.get_challenge_categories()


@router.get("/stats", response_model=ChallengeStats)
def get_stats() -> ChallengeStats:
    """Get aggregate statistics about challenges.

    Returns:
        Challenge statistics including total count and breakdowns.
    """
    stats = db.get_challenge_stats()
    return ChallengeStats(**stats)


@router.get("/{challenge_id}", response_model=ChallengeResponse)
def get_challenge(challenge_id: int) -> ChallengeResponse:
    """Get detailed information about a specific challenge.

    Args:
        challenge_id: The unique challenge identifier.

    Returns:
        Full challenge details including description, starter code, and test cases.

    Raises:
        HTTPException: 404 if the challenge is not found.
    """
    challenge = db.get_challenge_by_id(challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail=f"Challenge {challenge_id} not found")

    return ChallengeResponse(
        id=challenge["id"],
        title=challenge["title"],
        difficulty=challenge["difficulty"],
        category=challenge["category"],
        description=challenge["description"],
        starter_code=challenge["starter_code"],
        test_cases=challenge["test_cases"],
        hints=challenge["hints"],
        created_at=challenge["created_at"],
    )


@router.post("", response_model=MessageResponse, status_code=201)
def create_challenge(challenge: ChallengeCreate) -> MessageResponse:
    """Create a new custom challenge.

    Args:
        challenge: Challenge creation data.

    Returns:
        Success message with the new challenge ID.

    Raises:
        HTTPException: 400 if validation fails.
    """
    # Validate test cases
    if not challenge.test_cases:
        raise HTTPException(status_code=400, detail="At least one test case is required")

    # Validate starter code has at least one language
    if not challenge.starter_code:
        raise HTTPException(status_code=400, detail="At least one starter code is required")

    challenge_data = {
        "title": challenge.title,
        "difficulty": challenge.difficulty,
        "category": challenge.category,
        "description": challenge.description,
        "starter_code": challenge.starter_code,
        "test_cases": [tc.model_dump() for tc in challenge.test_cases],
        "solution": challenge.solution or {},
        "hints": challenge.hints,
    }

    new_id = db.create_challenge(challenge_data)

    return MessageResponse(message=f"Challenge created successfully with ID {new_id}")
