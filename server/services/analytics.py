"""Progress analytics service for CodeArena.

Provides completion rate calculations, difficulty distribution analysis,
language usage statistics, streak tracking, and achievement checking.
"""

from datetime import date, datetime, timedelta
from typing import Any, Dict, List, Optional

from server.database import Database


class AnalyticsService:
    """Service for computing user progress analytics and checking achievements.

    Attributes:
        db: Database instance for querying submission and progress data.
    """

    def __init__(self, db: Database) -> None:
        """Initialize the AnalyticsService.

        Args:
            db: Database instance to query for analytics data.
        """
        self.db = db

    def get_completion_rate(self) -> float:
        """Calculate the overall challenge completion rate.

        Returns:
            Completion percentage (0-100).
        """
        overview = self.db.get_progress_overview()
        return overview.get("completion_rate", 0.0)

    def get_difficulty_distribution(self) -> Dict[str, Dict[str, Any]]:
        """Get completion statistics broken down by difficulty.

        Returns:
            Dictionary mapping difficulty to total/completed/rate.
        """
        overview = self.db.get_progress_overview()
        distribution: Dict[str, Dict[str, Any]] = {}
        for difficulty, data in overview.get("by_difficulty", {}).items():
            total = data.get("total", 0)
            completed = data.get("completed", 0)
            rate = round(completed / total * 100, 1) if total > 0 else 0.0
            distribution[difficulty] = {
                "total": total,
                "completed": completed,
                "rate": rate,
            }
        return distribution

    def get_language_usage_stats(self) -> Dict[str, Dict[str, Any]]:
        """Get statistics about programming language usage.

        Returns:
            Dictionary mapping language to count and percentage.
        """
        stats = self.db.get_detailed_stats()
        lang_dist = stats.get("language_distribution", {})
        total = sum(lang_dist.values()) or 1

        result: Dict[str, Dict[str, Any]] = {}
        for lang, count in lang_dist.items():
            result[lang] = {
                "count": count,
                "percentage": round(count / total * 100, 1),
            }
        return result

    def get_streak_info(self) -> Dict[str, Any]:
        """Get current and longest daily streak information.

        Returns:
            Dictionary with current_streak, longest_streak, last_activity_date.
        """
        return self.db.get_streak_info()

    def check_and_unlock_achievements(self) -> List[Dict[str, Any]]:
        """Check all achievement conditions and unlock any newly earned ones.

        Returns:
            List of newly unlocked achievements.
        """
        newly_unlocked: List[Dict[str, Any]] = []
        achievements = self.db.get_achievements()
        stats = self.db.get_detailed_stats()
        overview = self.db.get_progress_overview()
        streak = self.db.get_streak_info()

        achievement_checks: Dict[str, bool] = {
            "First Steps": overview.get("completed", 0) >= 1,
            "Getting Warm": overview.get("completed", 0) >= 5,
            "On Fire": overview.get("completed", 0) >= 10,
            "Halfway There": overview.get("completed", 0) >= 25,
            "Completionist": (
                overview.get("completed", 0) >= overview.get("total_challenges", 0)
                and overview.get("total_challenges", 0) > 0
            ),
            "Speed Demon": stats.get("average_execution_time", 999) < 100 and stats.get("total_submissions", 0) > 0,
            "Polyglot": len(stats.get("language_distribution", {})) >= 3,
            "Streak Master": streak.get("current_streak", 0) >= 7,
        }

        # Perfectionist: complete a hard challenge on first try
        submissions = self.db.get_submissions(limit=1000)
        hard_challenges_passed_first_try = set()
        hard_challenge_attempts: Dict[int, int] = {}
        for sub in submissions:
            challenge_id = sub["challenge_id"]
            hard_challenge_attempts[challenge_id] = hard_challenge_attempts.get(challenge_id, 0) + 1
            if sub["passed"] and hard_challenge_attempts[challenge_id] == 1:
                # Check if this is a hard challenge
                challenge = self.db.get_challenge_by_id(challenge_id)
                if challenge and challenge.get("difficulty") == "hard":
                    hard_challenges_passed_first_try.add(challenge_id)
        achievement_checks["Perfectionist"] = len(hard_challenges_passed_first_try) > 0

        # Persistent: attempt a challenge 5+ times
        max_attempts = 0
        for count in hard_challenge_attempts.values():
            max_attempts = max(max_attempts, count)
        achievement_checks["Persistent"] = max_attempts >= 5

        # Check and unlock
        for achievement in achievements:
            name = achievement["name"]
            if name in achievement_checks and achievement_checks[name]:
                if not achievement["unlocked"]:
                    unlocked = self.db.unlock_achievement(achievement["id"])
                    if unlocked:
                        newly_unlocked.append({
                            "id": achievement["id"],
                            "name": achievement["name"],
                            "description": achievement["description"],
                            "icon": achievement["icon"],
                        })

        return newly_unlocked

    def get_category_progress(self) -> Dict[str, Dict[str, Any]]:
        """Get completion progress by category.

        Returns:
            Dictionary mapping category name to completion stats.
        """
        conn = self.db._get_connection()
        categories = self.db.get_challenge_categories()

        result: Dict[str, Dict[str, Any]] = {}
        for category in categories:
            total = conn.execute(
                "SELECT COUNT(*) FROM challenges WHERE category = ?", (category,)
            ).fetchone()[0]
            completed = conn.execute(
                """
                SELECT COUNT(*) FROM progress p
                JOIN challenges c ON p.challenge_id = c.id
                WHERE p.completed = 1 AND c.category = ?
                """,
                (category,),
            ).fetchone()[0]
            rate = round(completed / total * 100, 1) if total > 0 else 0.0
            result[category] = {
                "total": total,
                "completed": completed,
                "rate": rate,
            }
        return result

    def get_activity_heatmap(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get daily activity counts for the last N days.

        Args:
            days: Number of days to look back.

        Returns:
            List of {date, count} dictionaries.
        """
        conn = self.db._get_connection()
        since = (date.today() - timedelta(days=days)).isoformat()

        rows = conn.execute(
            """
            SELECT DATE(created_at) as day, COUNT(*) as count
            FROM submissions
            WHERE DATE(created_at) >= ?
            GROUP BY DATE(created_at)
            ORDER BY day
            """,
            (since,),
        ).fetchall()

        # Fill in missing days
        result: List[Dict[str, Any]] = []
        date_counts = {row["day"]: row["count"] for row in rows}

        for i in range(days):
            d = (date.today() - timedelta(days=days - 1 - i)).isoformat()
            result.append({
                "date": d,
                "count": date_counts.get(d, 0),
            })

        return result

    def get_success_rate_trend(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get daily success rate trend.

        Args:
            days: Number of days to analyze.

        Returns:
            List of {date, success_rate, total, passed} dictionaries.
        """
        conn = self.db._get_connection()
        since = (date.today() - timedelta(days=days)).isoformat()

        rows = conn.execute(
            """
            SELECT DATE(created_at) as day,
                   COUNT(*) as total,
                   SUM(CASE WHEN passed = 1 THEN 1 ELSE 0 END) as passed
            FROM submissions
            WHERE DATE(created_at) >= ?
            GROUP BY DATE(created_at)
            ORDER BY day
            """,
            (since,),
        ).fetchall()

        result: List[Dict[str, Any]] = []
        for row in rows:
            total = row["total"]
            passed = row["passed"]
            rate = round(passed / total * 100, 1) if total > 0 else 0.0
            result.append({
                "date": row["day"],
                "success_rate": rate,
                "total": total,
                "passed": passed,
            })

        return result


# Module-level analytics instance (will be initialized after db)
analytics_service: Optional[AnalyticsService] = None


def init_analytics(db: Database) -> AnalyticsService:
    """Initialize the global analytics service instance.

    Args:
        db: Database instance.

    Returns:
        The initialized AnalyticsService.
    """
    global analytics_service
    analytics_service = AnalyticsService(db)
    return analytics_service
