"""SQLite database layer for CodeArena.

Provides initialization, CRUD operations, and query helpers for all
database tables: challenges, submissions, progress, achievements.
"""

import json
import sqlite3
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from server.config import settings


class Database:
    """SQLite database manager with connection pooling and auto-initialization.

    Attributes:
        db_path: Path to the SQLite database file.
    """

    def __init__(self, db_path: Optional[str] = None) -> None:
        """Initialize the Database with the given path.

        Args:
            db_path: Path to the SQLite database file. Defaults to settings.
        """
        self.db_path = db_path or settings.DATABASE_PATH
        self._conn: Optional[sqlite3.Connection] = None

    def _get_connection(self) -> sqlite3.Connection:
        """Get or create a database connection.

        Returns:
            sqlite3.Connection: A connection with row factory enabled.
        """
        if self._conn is None:
            self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA journal_mode=WAL")
            self._conn.execute("PRAGMA foreign_keys=ON")
        return self._conn

    def initialize(self) -> None:
        """Create all tables and seed initial data if the database is new."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS challenges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                difficulty TEXT NOT NULL CHECK(difficulty IN ('easy', 'medium', 'hard')),
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                starter_code TEXT NOT NULL DEFAULT '{}',
                test_cases TEXT NOT NULL DEFAULT '[]',
                solution TEXT NOT NULL DEFAULT '{}',
                hints TEXT NOT NULL DEFAULT '[]',
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                challenge_id INTEGER NOT NULL,
                language TEXT NOT NULL,
                code TEXT NOT NULL,
                passed INTEGER NOT NULL DEFAULT 0,
                execution_time REAL NOT NULL DEFAULT 0.0,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                FOREIGN KEY (challenge_id) REFERENCES challenges(id)
            );

            CREATE TABLE IF NOT EXISTS progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                challenge_id INTEGER NOT NULL UNIQUE,
                completed INTEGER NOT NULL DEFAULT 0,
                attempts INTEGER NOT NULL DEFAULT 0,
                best_time REAL,
                hints_used INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY (challenge_id) REFERENCES challenges(id)
            );

            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT NOT NULL,
                icon TEXT NOT NULL DEFAULT '',
                unlocked INTEGER NOT NULL DEFAULT 0
            );

            CREATE INDEX IF NOT EXISTS idx_submissions_challenge
                ON submissions(challenge_id);
            CREATE INDEX IF NOT EXISTS idx_submissions_created
                ON submissions(created_at);
            CREATE INDEX IF NOT EXISTS idx_progress_challenge
                ON progress(challenge_id);
            CREATE INDEX IF NOT EXISTS idx_challenges_difficulty
                ON challenges(difficulty);
            CREATE INDEX IF NOT EXISTS idx_challenges_category
                ON challenges(category);
        """)

        conn.commit()

        # Seed achievements if empty
        self._seed_achievements(cursor, conn)

        # Seed challenges if empty
        self._seed_challenges_if_empty(cursor, conn)

    def _seed_achievements(self, cursor: sqlite3.Cursor, conn: sqlite3.Connection) -> None:
        """Insert default achievements if the table is empty.

        Args:
            cursor: Database cursor.
            conn: Database connection for committing.
        """
        cursor.execute("SELECT COUNT(*) FROM achievements")
        if cursor.fetchone()[0] == 0:
            achievements = [
                ("First Steps", "Complete your first challenge", "footprints"),
                ("Getting Warm", "Complete 5 challenges", "fire"),
                ("On Fire", "Complete 10 challenges", "fireworks"),
                ("Halfway There", "Complete 25 challenges", "mountain"),
                ("Completionist", "Complete all challenges", "trophy"),
                ("Speed Demon", "Complete a challenge in under 100ms", "zap"),
                ("Polyglot", "Solve challenges in 3 different languages", "globe"),
                ("Perfectionist", "Complete a hard challenge on the first try", "star"),
                ("Streak Master", "Maintain a 7-day streak", "calendar"),
                ("Persistent", "Attempt a challenge 5 or more times", "retry"),
            ]
            cursor.executemany(
                "INSERT INTO achievements (name, description, icon) VALUES (?, ?, ?)",
                achievements,
            )
            conn.commit()

    def _seed_challenges_if_empty(self, cursor: sqlite3.Cursor, conn: sqlite3.Connection) -> None:
        """Load built-in challenges if the challenges table is empty.

        Args:
            cursor: Database cursor.
            conn: Database connection for committing.
        """
        cursor.execute("SELECT COUNT(*) FROM challenges")
        if cursor.fetchone()[0] == 0:
            from server.challenges_data import BUILT_IN_CHALLENGES
            for challenge in BUILT_IN_CHALLENGES:
                cursor.execute(
                    """
                    INSERT INTO challenges
                        (title, difficulty, category, description, starter_code,
                         test_cases, solution, hints)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        challenge["title"],
                        challenge["difficulty"],
                        challenge["category"],
                        challenge["description"],
                        json.dumps(challenge["starter_code"]),
                        json.dumps(challenge["test_cases"]),
                        json.dumps(challenge.get("solution", {})),
                        json.dumps(challenge.get("hints", [])),
                    ),
                )
            conn.commit()

    # ------------------------------------------------------------------
    # Challenge CRUD
    # ------------------------------------------------------------------

    def get_challenges(
        self,
        difficulty: Optional[str] = None,
        category: Optional[str] = None,
        search: Optional[str] = None,
        limit: int = 100,
        offset: int = 0,
    ) -> List[Dict[str, Any]]:
        """List challenges with optional filters.

        Args:
            difficulty: Filter by difficulty level.
            category: Filter by category name.
            search: Search term for title (case-insensitive).
            limit: Maximum number of results.
            offset: Number of results to skip.

        Returns:
            List of challenge dictionaries.
        """
        conn = self._get_connection()
        query = "SELECT * FROM challenges WHERE 1=1"
        params: List[Any] = []

        if difficulty:
            query += " AND difficulty = ?"
            params.append(difficulty)
        if category:
            query += " AND category = ?"
            params.append(category)
        if search:
            query += " AND title LIKE ?"
            params.append(f"%{search}%")

        query += " ORDER BY id ASC LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        rows = conn.execute(query, params).fetchall()
        return [self._row_to_challenge(row) for row in rows]

    def get_challenge_by_id(self, challenge_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a single challenge by its ID.

        Args:
            challenge_id: The unique challenge identifier.

        Returns:
            Challenge dictionary or None if not found.
        """
        conn = self._get_connection()
        row = conn.execute(
            "SELECT * FROM challenges WHERE id = ?", (challenge_id,)
        ).fetchone()
        if row is None:
            return None
        return self._row_to_challenge(row)

    def create_challenge(self, challenge_data: Dict[str, Any]) -> int:
        """Insert a new challenge and return its ID.

        Args:
            challenge_data: Dictionary containing all challenge fields.

        Returns:
            The ID of the newly created challenge.
        """
        conn = self._get_connection()
        cursor = conn.execute(
            """
            INSERT INTO challenges
                (title, difficulty, category, description, starter_code,
                 test_cases, solution, hints)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                challenge_data["title"],
                challenge_data["difficulty"],
                challenge_data["category"],
                challenge_data["description"],
                json.dumps(challenge_data.get("starter_code", {})),
                json.dumps(challenge_data.get("test_cases", [])),
                json.dumps(challenge_data.get("solution", {})),
                json.dumps(challenge_data.get("hints", [])),
            ),
        )
        conn.commit()
        return cursor.lastrowid  # type: ignore[return-value]

    def get_challenge_categories(self) -> List[str]:
        """Return a list of distinct challenge categories.

        Returns:
            Sorted list of category names.
        """
        conn = self._get_connection()
        rows = conn.execute(
            "SELECT DISTINCT category FROM challenges ORDER BY category"
        ).fetchall()
        return [row["category"] for row in rows]

    def get_challenge_stats(self) -> Dict[str, Any]:
        """Return aggregate statistics about challenges.

        Returns:
            Dictionary with total count, by_difficulty, and by_category.
        """
        conn = self._get_connection()

        total = conn.execute("SELECT COUNT(*) FROM challenges").fetchone()[0]

        by_difficulty_rows = conn.execute(
            "SELECT difficulty, COUNT(*) as cnt FROM challenges GROUP BY difficulty"
        ).fetchall()
        by_difficulty = {row["difficulty"]: row["cnt"] for row in by_difficulty_rows}

        by_category_rows = conn.execute(
            "SELECT category, COUNT(*) as cnt FROM challenges GROUP BY category"
        ).fetchall()
        by_category = {row["category"]: row["cnt"] for row in by_category_rows}

        return {
            "total": total,
            "by_difficulty": by_difficulty,
            "by_category": by_category,
        }

    # ------------------------------------------------------------------
    # Submissions
    # ------------------------------------------------------------------

    def create_submission(
        self,
        challenge_id: int,
        language: str,
        code: str,
        passed: bool,
        execution_time: float,
    ) -> int:
        """Record a code submission.

        Args:
            challenge_id: The challenge this submission is for.
            language: Programming language used.
            code: The submitted source code.
            passed: Whether all test cases passed.
            execution_time: Execution time in milliseconds.

        Returns:
            The ID of the new submission.
        """
        conn = self._get_connection()
        cursor = conn.execute(
            """
            INSERT INTO submissions (challenge_id, language, code, passed, execution_time)
            VALUES (?, ?, ?, ?, ?)
            """,
            (challenge_id, language, code, int(passed), execution_time),
        )
        conn.commit()
        return cursor.lastrowid  # type: ignore[return-value]

    def get_submissions(
        self,
        challenge_id: Optional[int] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> List[Dict[str, Any]]:
        """Retrieve submissions, optionally filtered by challenge.

        Args:
            challenge_id: Filter by challenge ID.
            limit: Maximum number of results.
            offset: Number of results to skip.

        Returns:
            List of submission dictionaries.
        """
        conn = self._get_connection()
        if challenge_id:
            rows = conn.execute(
                """
                SELECT * FROM submissions
                WHERE challenge_id = ?
                ORDER BY created_at DESC LIMIT ? OFFSET ?
                """,
                (challenge_id, limit, offset),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT * FROM submissions
                ORDER BY created_at DESC LIMIT ? OFFSET ?
                """,
                (limit, offset),
            ).fetchall()
        return [dict(row) for row in rows]

    def get_recent_submissions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get the most recent submissions.

        Args:
            limit: Maximum number of submissions to return.

        Returns:
            List of recent submission dictionaries.
        """
        conn = self._get_connection()
        rows = conn.execute(
            """
            SELECT s.*, c.title as challenge_title, c.difficulty
            FROM submissions s
            JOIN challenges c ON s.challenge_id = c.id
            ORDER BY s.created_at DESC LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]

    # ------------------------------------------------------------------
    # Progress
    # ------------------------------------------------------------------

    def get_progress(self, challenge_id: int) -> Optional[Dict[str, Any]]:
        """Get progress for a specific challenge.

        Args:
            challenge_id: The challenge to look up.

        Returns:
            Progress dictionary or None.
        """
        conn = self._get_connection()
        row = conn.execute(
            "SELECT * FROM progress WHERE challenge_id = ?", (challenge_id,)
        ).fetchone()
        if row is None:
            return None
        return dict(row)

    def get_all_progress(self) -> List[Dict[str, Any]]:
        """Get progress records for all challenges.

        Returns:
            List of progress dictionaries.
        """
        conn = self._get_connection()
        rows = conn.execute("SELECT * FROM progress ORDER BY challenge_id").fetchall()
        return [dict(row) for row in rows]

    def upsert_progress(
        self,
        challenge_id: int,
        passed: bool,
        execution_time: float,
        hints_used_increment: int = 0,
    ) -> Dict[str, Any]:
        """Create or update progress for a challenge.

        Args:
            challenge_id: The challenge to update.
            passed: Whether the submission passed.
            execution_time: Execution time of this attempt.
            hints_used_increment: Additional hints used in this attempt.

        Returns:
            The updated progress dictionary.
        """
        conn = self._get_connection()
        existing = self.get_progress(challenge_id)

        if existing:
            new_attempts = existing["attempts"] + 1
            new_best_time = existing["best_time"]
            if existing["best_time"] is None or execution_time < existing["best_time"]:
                new_best_time = execution_time
            new_completed = existing["completed"] or int(passed)
            new_hints = existing["hints_used"] + hints_used_increment

            conn.execute(
                """
                UPDATE progress
                SET attempts = ?, best_time = ?, completed = ?, hints_used = ?
                WHERE challenge_id = ?
                """,
                (new_attempts, new_best_time, new_completed, new_hints, challenge_id),
            )
            conn.commit()

            return {
                "challenge_id": challenge_id,
                "completed": bool(new_completed),
                "attempts": new_attempts,
                "best_time": new_best_time,
                "hints_used": new_hints,
            }
        else:
            conn.execute(
                """
                INSERT INTO progress (challenge_id, completed, attempts, best_time, hints_used)
                VALUES (?, ?, 1, ?, ?)
                """,
                (challenge_id, int(passed), execution_time, hints_used_increment),
            )
            conn.commit()

            return {
                "challenge_id": challenge_id,
                "completed": bool(passed),
                "attempts": 1,
                "best_time": execution_time,
                "hints_used": hints_used_increment,
            }

    def get_progress_overview(self) -> Dict[str, Any]:
        """Generate a high-level progress overview.

        Returns:
            Dictionary with total, completed, completion_rate, and breakdowns.
        """
        conn = self._get_connection()

        total_challenges = conn.execute(
            "SELECT COUNT(*) FROM challenges"
        ).fetchone()[0]

        completed = conn.execute(
            "SELECT COUNT(*) FROM progress WHERE completed = 1"
        ).fetchone()[0]

        completion_rate = round(completed / total_challenges * 100, 1) if total_challenges > 0 else 0.0

        # By difficulty
        by_difficulty = {}
        for diff in ["easy", "medium", "hard"]:
            total_d = conn.execute(
                "SELECT COUNT(*) FROM challenges WHERE difficulty = ?", (diff,)
            ).fetchone()[0]
            completed_d = conn.execute(
                """
                SELECT COUNT(*) FROM progress p
                JOIN challenges c ON p.challenge_id = c.id
                WHERE p.completed = 1 AND c.difficulty = ?
                """,
                (diff,),
            ).fetchone()[0]
            by_difficulty[diff] = {"total": total_d, "completed": completed_d}

        recent = self.get_recent_submissions(10)

        return {
            "total_challenges": total_challenges,
            "completed": completed,
            "completion_rate": completion_rate,
            "by_difficulty": by_difficulty,
            "recent_submissions": recent,
        }

    # ------------------------------------------------------------------
    # Achievements
    # ------------------------------------------------------------------

    def get_achievements(self) -> List[Dict[str, Any]]:
        """Get all achievements with their unlock status.

        Returns:
            List of achievement dictionaries.
        """
        conn = self._get_connection()
        rows = conn.execute("SELECT * FROM achievements ORDER BY id").fetchall()
        return [dict(row) for row in rows]

    def unlock_achievement(self, achievement_id: int) -> bool:
        """Mark an achievement as unlocked.

        Args:
            achievement_id: The achievement to unlock.

        Returns:
            True if the achievement was newly unlocked, False if already unlocked.
        """
        conn = self._get_connection()
        row = conn.execute(
            "SELECT unlocked FROM achievements WHERE id = ?", (achievement_id,)
        ).fetchone()
        if row is None:
            return False
        if row["unlocked"]:
            return False
        conn.execute(
            "UPDATE achievements SET unlocked = 1 WHERE id = ?",
            (achievement_id,),
        )
        conn.commit()
        return True

    # ------------------------------------------------------------------
    # Statistics helpers
    # ------------------------------------------------------------------

    def get_detailed_stats(self) -> Dict[str, Any]:
        """Generate detailed submission statistics.

        Returns:
            Dictionary with submission counts, success rates, timing, and breakdowns.
        """
        conn = self._get_connection()

        total_submissions = conn.execute(
            "SELECT COUNT(*) FROM submissions"
        ).fetchone()[0]

        successful = conn.execute(
            "SELECT COUNT(*) FROM submissions WHERE passed = 1"
        ).fetchone()[0]

        success_rate = round(successful / total_submissions * 100, 1) if total_submissions > 0 else 0.0

        time_row = conn.execute(
            "SELECT COALESCE(SUM(execution_time), 0), COALESCE(AVG(execution_time), 0) FROM submissions"
        ).fetchone()
        total_time = round(time_row[0], 2)
        avg_time = round(time_row[1], 2)

        lang_rows = conn.execute(
            "SELECT language, COUNT(*) as cnt FROM submissions GROUP BY language"
        ).fetchall()
        language_distribution = {row["language"]: row["cnt"] for row in lang_rows}

        diff_rows = conn.execute(
            """
            SELECT c.difficulty,
                   COUNT(*) as total,
                   SUM(CASE WHEN s.passed = 1 THEN 1 ELSE 0 END) as passed
            FROM submissions s
            JOIN challenges c ON s.challenge_id = c.id
            GROUP BY c.difficulty
            """
        ).fetchall()
        difficulty_breakdown = {
            row["difficulty"]: {"total": row["total"], "passed": row["passed"]}
            for row in diff_rows
        }

        return {
            "total_submissions": total_submissions,
            "successful_submissions": successful,
            "success_rate": success_rate,
            "total_execution_time": total_time,
            "average_execution_time": avg_time,
            "language_distribution": language_distribution,
            "difficulty_breakdown": difficulty_breakdown,
        }

    def get_streak_info(self) -> Dict[str, Any]:
        """Calculate the current and longest daily streak.

        Returns:
            Dictionary with current_streak, longest_streak, and last_activity_date.
        """
        conn = self._get_connection()

        dates_rows = conn.execute(
            "SELECT DISTINCT DATE(created_at) as d FROM submissions ORDER BY d DESC"
        ).fetchall()

        if not dates_rows:
            return {
                "current_streak": 0,
                "longest_streak": 0,
                "last_activity_date": None,
            }

        dates = [row["d"] for row in dates_rows]

        # Calculate current streak from today
        from datetime import date, timedelta

        today = date.today().isoformat()
        yesterday = (date.today() - timedelta(days=1)).isoformat()

        current_streak = 0
        if dates[0] == today or dates[0] == yesterday:
            current_streak = 1
            for i in range(1, len(dates)):
                prev = date.fromisoformat(dates[i - 1])
                curr = date.fromisoformat(dates[i])
                if (prev - curr).days == 1:
                    current_streak += 1
                else:
                    break

        # Calculate longest streak
        longest_streak = 1
        streak = 1
        for i in range(1, len(dates)):
            prev = date.fromisoformat(dates[i - 1])
            curr = date.fromisoformat(dates[i])
            if (prev - curr).days == 1:
                streak += 1
                longest_streak = max(longest_streak, streak)
            else:
                streak = 1

        if len(dates) == 1:
            longest_streak = 1

        return {
            "current_streak": current_streak,
            "longest_streak": longest_streak,
            "last_activity_date": dates[0],
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _row_to_challenge(row: sqlite3.Row) -> Dict[str, Any]:
        """Convert a database row to a challenge dictionary.

        Args:
            row: A sqlite3.Row from the challenges table.

        Returns:
            Dictionary with JSON fields parsed.
        """
        return {
            "id": row["id"],
            "title": row["title"],
            "difficulty": row["difficulty"],
            "category": row["category"],
            "description": row["description"],
            "starter_code": json.loads(row["starter_code"]),
            "test_cases": json.loads(row["test_cases"]),
            "solution": json.loads(row["solution"]),
            "hints": json.loads(row["hints"]),
            "created_at": row["created_at"],
        }

    def close(self) -> None:
        """Close the database connection."""
        if self._conn is not None:
            self._conn.close()
            self._conn = None


# Module-level singleton
db = Database()
