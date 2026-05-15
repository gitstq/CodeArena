"""Learning progress tracking routes.

Provides endpoints for viewing progress overview, updating progress
after submissions, listing achievements, and getting detailed statistics.
"""

from typing import Any, Dict, List

from fastapi import APIRouter, HTTPException

from server.database import db
from server.models import (
    AchievementResponse,
    DetailedStats,
    MessageResponse,
    ProgressOverview,
    ProgressResponse,
    StreakInfo,
)

router = APIRouter(prefix="/api/progress", tags=["progress"])


@router.get("", response_model=ProgressOverview)
def get_progress_overview() -> ProgressOverview:
    """Get the user's overall progress summary.

    Returns:
        Overview including total challenges, completed count, completion rate,
        difficulty breakdown, and recent submissions.
    """
    overview = db.get_progress_overview()
    return ProgressOverview(**overview)


@router.post("/{challenge_id}", response_model=ProgressResponse)
def update_progress(
    challenge_id: int,
    passed: bool = True,
    execution_time: float = 0.0,
    hints_used: int = 0,
) -> ProgressResponse:
    """Update progress for a specific challenge after a submission.

    Args:
        challenge_id: The challenge to update progress for.
        passed: Whether the submission passed all test cases.
        execution_time: Execution time of the submission in milliseconds.
        hints_used: Number of hints used in this attempt.

    Returns:
        Updated progress record.

    Raises:
        HTTPException: 404 if the challenge is not found.
    """
    challenge = db.get_challenge_by_id(challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail=f"Challenge {challenge_id} not found")

    progress = db.upsert_progress(
        challenge_id=challenge_id,
        passed=passed,
        execution_time=execution_time,
        hints_used_increment=hints_used,
    )

    return ProgressResponse(**progress)


@router.get("/achievements", response_model=List[AchievementResponse])
def get_achievements() -> List[AchievementResponse]:
    """Get all achievements and their unlock status.

    Returns:
        List of achievements with name, description, icon, and unlock status.
    """
    achievements = db.get_achievements()
    return [
        AchievementResponse(
            id=a["id"],
            name=a["name"],
            description=a["description"],
            icon=a["icon"],
            unlocked=bool(a["unlocked"]),
        )
        for a in achievements
    ]


@router.get("/stats", response_model=DetailedStats)
def get_detailed_stats() -> DetailedStats:
    """Get detailed submission statistics.

    Returns:
        Statistics including total submissions, success rate, timing,
        language distribution, and difficulty breakdown.
    """
    stats = db.get_detailed_stats()
    return DetailedStats(**stats)


@router.get("/streak", response_model=StreakInfo)
def get_streak_info() -> StreakInfo:
    """Get daily streak information.

    Returns:
        Current streak, longest streak, and last activity date.
    """
    streak = db.get_streak_info()
    return StreakInfo(**streak)


@router.get("/category", response_model=Dict[str, Any])
def get_category_progress() -> Dict[str, Any]:
    """Get progress broken down by category.

    Returns:
        Dictionary mapping category names to completion statistics.
    """
    from server.services.analytics import init_analytics

    analytics = init_analytics(db)
    return analytics.get_category_progress()


@router.get("/activity", response_model=List[Dict[str, Any]])
def get_activity_heatmap(
    days: int = 30,
) -> List[Dict[str, Any]]:
    """Get daily activity counts for the last N days.

    Args:
        days: Number of days to look back (default 30).

    Returns:
        List of daily activity counts.
    """
    from server.services.analytics import init_analytics

    analytics = init_analytics(db)
    return analytics.get_activity_heatmap(days=days)


@router.get("/trend", response_model=List[Dict[str, Any]])
def get_success_rate_trend(
    days: int = 7,
) -> List[Dict[str, Any]]:
    """Get daily success rate trend.

    Args:
        days: Number of days to analyze (default 7).

    Returns:
        List of daily success rate data points.
    """
    from server.services.analytics import init_analytics

    analytics = init_analytics(db)
    return analytics.get_success_rate_trend(days=days)
