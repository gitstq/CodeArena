"""Data models for CodeArena using Pydantic v2.

Defines request/response schemas and internal data structures.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Challenge Models
# ---------------------------------------------------------------------------

class TestCase(BaseModel):
    """A single test case for a coding challenge.

    Attributes:
        input: The input to feed to the solution function.
        expected: The expected output from the solution function.
    """

    input: str
    expected: str


class ChallengeCreate(BaseModel):
    """Schema for creating a new challenge.

    Attributes:
        title: The display title of the challenge.
        difficulty: One of 'easy', 'medium', 'hard'.
        category: The category the challenge belongs to.
        description: Full problem description in markdown.
        starter_code: Language-keyed starter code snippets.
        test_cases: List of input/expected pairs.
        solution: Language-keyed solution code snippets.
        hints: Progressive hint list.
    """

    title: str
    difficulty: str = Field(..., pattern=r"^(easy|medium|hard)$")
    category: str
    description: str
    starter_code: Dict[str, str]
    test_cases: List[TestCase]
    solution: Optional[Dict[str, str]] = None
    hints: List[str] = Field(default_factory=list)


class ChallengeResponse(BaseModel):
    """Schema for returning challenge data to the client.

    Attributes:
        id: Unique challenge identifier.
        title: Display title.
        difficulty: easy / medium / hard.
        category: Category name.
        description: Full problem description.
        starter_code: Language-keyed starter code.
        test_cases: Visible test cases (may be partial).
        hints: Progressive hints.
        created_at: Timestamp of creation.
    """

    id: int
    title: str
    difficulty: str
    category: str
    description: str
    starter_code: Dict[str, str]
    test_cases: List[Dict[str, str]]
    hints: List[str]
    created_at: str


class ChallengeListItem(BaseModel):
    """Compact representation used in list views.

    Attributes:
        id: Unique challenge identifier.
        title: Display title.
        difficulty: easy / medium / hard.
        category: Category name.
    """

    id: int
    title: str
    difficulty: str
    category: str


class ChallengeStats(BaseModel):
    """Aggregate statistics about challenges.

    Attributes:
        total: Total number of challenges.
        by_difficulty: Count per difficulty level.
        by_category: Count per category.
    """

    total: int
    by_difficulty: Dict[str, int]
    by_category: Dict[str, int]


# ---------------------------------------------------------------------------
# Execution Models
# ---------------------------------------------------------------------------

class ExecutionRequest(BaseModel):
    """Schema for a code execution request.

    Attributes:
        code: The source code to execute.
        language: Target language (python, javascript, go, rust).
        test_cases: List of test cases to validate against.
        timeout: Optional per-request timeout override in seconds.
    """

    code: str
    language: str = Field(..., pattern=r"^(python|javascript|go|rust)$")
    test_cases: List[TestCase]
    timeout: Optional[int] = None


class TestResult(BaseModel):
    """Result of running a single test case.

    Attributes:
        passed: Whether the output matched the expected value.
        input: The input that was used.
        expected: The expected output.
        actual: The actual output produced.
        error: Optional error message if execution failed.
    """

    passed: bool
    input: str
    expected: str
    actual: str
    error: Optional[str] = None


class ExecutionResponse(BaseModel):
    """Schema for returning execution results.

    Attributes:
        passed: Whether all test cases passed.
        results: Per-test-case results.
        execution_time: Total execution time in milliseconds.
        output: Combined stdout from execution.
        error: Combined stderr / error message.
    """

    passed: bool
    results: List[TestResult]
    execution_time: float
    output: str
    error: Optional[str] = None


# ---------------------------------------------------------------------------
# Submission Models
# ---------------------------------------------------------------------------

class SubmissionResponse(BaseModel):
    """Schema for returning submission data.

    Attributes:
        id: Unique submission identifier.
        challenge_id: Associated challenge.
        language: Language used.
        code: Submitted source code.
        passed: Whether all tests passed.
        execution_time: Execution time in milliseconds.
        created_at: Timestamp.
    """

    id: int
    challenge_id: int
    language: str
    code: str
    passed: bool
    execution_time: float
    created_at: str


# ---------------------------------------------------------------------------
# Progress Models
# ---------------------------------------------------------------------------

class ProgressResponse(BaseModel):
    """Schema for returning progress data.

    Attributes:
        challenge_id: Associated challenge.
        completed: Whether the challenge has been solved.
        attempts: Number of submission attempts.
        best_time: Best execution time achieved.
        hints_used: Number of hints used.
    """

    challenge_id: int
    completed: bool
    attempts: int
    best_time: Optional[float]
    hints_used: int


class ProgressOverview(BaseModel):
    """High-level progress summary.

    Attributes:
        total_challenges: Total available challenges.
        completed: Number of completed challenges.
        completion_rate: Percentage of challenges completed.
        by_difficulty: Completion stats per difficulty.
        recent_submissions: Last N submissions.
    """

    total_challenges: int
    completed: int
    completion_rate: float
    by_difficulty: Dict[str, Dict[str, int]]
    recent_submissions: List[Dict[str, Any]]


class AchievementResponse(BaseModel):
    """Schema for returning achievement data.

    Attributes:
        id: Unique identifier.
        name: Display name.
        description: What the achievement represents.
        icon: Emoji or icon identifier.
        unlocked: Whether the user has earned this achievement.
    """

    id: int
    name: str
    description: str
    icon: str
    unlocked: bool


class StreakInfo(BaseModel):
    """Schema for daily streak data.

    Attributes:
        current_streak: Consecutive days with at least one submission.
        longest_streak: All-time longest streak.
        last_activity_date: Date of the most recent activity.
    """

    current_streak: int
    longest_streak: int
    last_activity_date: Optional[str]


class DetailedStats(BaseModel):
    """Detailed user statistics.

    Attributes:
        total_submissions: Total number of submissions.
        successful_submissions: Number of successful submissions.
        success_rate: Percentage of successful submissions.
        total_execution_time: Cumulative execution time in ms.
        average_execution_time: Average execution time in ms.
        language_distribution: Submissions count per language.
        difficulty_breakdown: Success/failure per difficulty.
    """

    total_submissions: int
    successful_submissions: int
    success_rate: float
    total_execution_time: float
    average_execution_time: float
    language_distribution: Dict[str, int]
    difficulty_breakdown: Dict[str, Dict[str, int]]


# ---------------------------------------------------------------------------
# AI Mentor Models
# ---------------------------------------------------------------------------

class AIReviewRequest(BaseModel):
    """Schema for requesting an AI code review.

    Attributes:
        code: The source code to review.
        language: Programming language.
        challenge_id: Optional challenge context for targeted feedback.
    """

    code: str
    language: str
    challenge_id: Optional[int] = None


class AIHintRequest(BaseModel):
    """Schema for requesting a hint.

    Attributes:
        challenge_id: The challenge to get a hint for.
        hint_level: Progressive hint level (1-3).
        code: Optional current code for context-aware hints.
    """

    challenge_id: int
    hint_level: int = Field(default=1, ge=1, le=3)
    code: Optional[str] = None


class AIExplainRequest(BaseModel):
    """Schema for requesting an error explanation.

    Attributes:
        code: The source code that produced the error.
        language: Programming language.
        error: The error message to explain.
        challenge_id: Optional challenge context.
    """

    code: str
    language: str
    error: str
    challenge_id: Optional[int] = None


class AIReviewResponse(BaseModel):
    """Schema for AI review results.

    Attributes:
        feedback: The review feedback text.
        score: Optional quality score (0-100).
        suggestions: List of improvement suggestions.
        is_ai_generated: Whether the feedback came from an AI model.
    """

    feedback: str
    score: Optional[int] = None
    suggestions: List[str]
    is_ai_generated: bool


class AIHintResponse(BaseModel):
    """Schema for hint response.

    Attributes:
        hint: The hint text.
        hint_level: Which hint level was returned.
        is_ai_generated: Whether the hint came from an AI model.
    """

    hint: str
    hint_level: int
    is_ai_generated: bool


class AIExplainResponse(BaseModel):
    """Schema for error explanation response.

    Attributes:
        explanation: The error explanation.
        is_ai_generated: Whether the explanation came from an AI model.
    """

    explanation: str
    is_ai_generated: bool


# ---------------------------------------------------------------------------
# Generic Models
# ---------------------------------------------------------------------------

class HealthResponse(BaseModel):
    """Health check response.

    Attributes:
        status: Service status string.
        version: Application version.
        timestamp: Current server time.
    """

    status: str
    version: str
    timestamp: str


class MessageResponse(BaseModel):
    """Generic message response.

    Attributes:
        message: The message text.
    """

    message: str
