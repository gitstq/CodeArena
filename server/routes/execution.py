"""Code execution endpoint.

Provides a secure endpoint for executing user code against test cases
with timeout handling and resource limits.
"""

from fastapi import APIRouter, HTTPException

from server.database import db
from server.models import (
    ExecutionRequest,
    ExecutionResponse,
    SubmissionResponse,
    TestResult,
)
from server.services.executor import CodeExecutor, ExecutionError

router = APIRouter(prefix="/api", tags=["execution"])

executor = CodeExecutor()


@router.post("/execute", response_model=ExecutionResponse)
def execute_code(request: ExecutionRequest) -> ExecutionResponse:
    """Execute code against test cases and return results.

    Supports Python, JavaScript, Go, and Rust. Code is executed in a
    subprocess with configurable timeout and resource limits.

    Args:
        request: Execution request containing code, language, and test cases.

    Returns:
        Execution results including per-test-case pass/fail, timing, and output.

    Raises:
        HTTPException: 400 if the request is invalid or language unsupported.
        HTTPException: 500 if execution fails unexpectedly.
    """
    # Validate code length
    if len(request.code) > 65536:
        raise HTTPException(
            status_code=400,
            detail=f"Code exceeds maximum length of 65536 characters (got {len(request.code)})",
        )

    # Validate test cases
    if not request.test_cases:
        raise HTTPException(status_code=400, detail="At least one test case is required")

    # Validate language
    from server.config import settings

    if request.language not in settings.SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported language: {request.language}. Supported: {settings.SUPPORTED_LANGUAGES}",
        )

    try:
        result = executor.execute(
            code=request.code,
            language=request.language,
            test_cases=[tc.model_dump() for tc in request.test_cases],
            timeout=request.timeout,
        )

        test_results = [
            TestResult(
                passed=r["passed"],
                input=r["input"],
                expected=r["expected"],
                actual=r["actual"],
                error=r.get("error"),
            )
            for r in result["results"]
        ]

        return ExecutionResponse(
            passed=result["passed"],
            results=test_results,
            execution_time=result["execution_time"],
            output=result["output"],
            error=result.get("error"),
        )

    except ExecutionError as e:
        raise HTTPException(
            status_code=422,
            detail=f"Execution error: {e.message}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal execution error: {str(e)}",
        )


@router.post("/submit/{challenge_id}", response_model=SubmissionResponse)
def submit_solution(
    challenge_id: int,
    request: ExecutionRequest,
) -> SubmissionResponse:
    """Submit a solution for a challenge.

    Executes the code, records the submission, and updates progress.

    Args:
        challenge_id: The challenge to submit against.
        request: Execution request with code, language, and test cases.

    Returns:
        Submission record with results.

    Raises:
        HTTPException: 404 if challenge not found.
        HTTPException: 400 if request is invalid.
    """
    # Verify challenge exists
    challenge = db.get_challenge_by_id(challenge_id)
    if challenge is None:
        raise HTTPException(status_code=404, detail=f"Challenge {challenge_id} not found")

    # Use challenge test cases if not provided in request
    test_cases = [tc.model_dump() for tc in request.test_cases]
    if not test_cases and challenge.get("test_cases"):
        test_cases = challenge["test_cases"]

    if not test_cases:
        raise HTTPException(status_code=400, detail="No test cases available")

    try:
        result = executor.execute(
            code=request.code,
            language=request.language,
            test_cases=test_cases,
            timeout=request.timeout,
        )

        # Record submission
        submission_id = db.create_submission(
            challenge_id=challenge_id,
            language=request.language,
            code=request.code,
            passed=result["passed"],
            execution_time=result["execution_time"],
        )

        # Update progress
        db.upsert_progress(
            challenge_id=challenge_id,
            passed=result["passed"],
            execution_time=result["execution_time"],
        )

        # Check achievements
        from server.services.analytics import init_analytics

        analytics = init_analytics(db)
        analytics.check_and_unlock_achievements()

        return SubmissionResponse(
            id=submission_id,
            challenge_id=challenge_id,
            language=request.language,
            code=request.code,
            passed=result["passed"],
            execution_time=result["execution_time"],
            created_at="",  # Will be filled by DB
        )

    except ExecutionError as e:
        raise HTTPException(
            status_code=422,
            detail=f"Execution error: {e.message}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal execution error: {str(e)}",
        )
