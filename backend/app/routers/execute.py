from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_content_loader
from app.models import RunHistory
from app.schemas.execute import CheckRequest, CheckResponse, RunRequest, RunResponse
from app.services.content_loader import ContentLoader, ContentNotFoundError
from app.services.executor import PythonExecutor
from app.services.grader import GradingService
from app.services.progress_service import ProgressService

router = APIRouter(tags=["execute"])


def _resolve_stdin(
    request_stdin: str,
    requires_input: bool,
    stdin_lines: list[str],
) -> str:
    if request_stdin:
        return request_stdin
    if not requires_input:
        return ""
    if stdin_lines:
        return "\n".join(stdin_lines) + "\n"
    raise HTTPException(
        status_code=400,
        detail="This exercise requires input() but no stdin lines are configured.",
    )


@router.post("/execute/run", response_model=RunResponse)
def run_code(
    body: RunRequest,
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> RunResponse:
    try:
        exercise = loader.load_exercise(body.exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    stdin = _resolve_stdin(body.stdin, exercise.requires_input, exercise.stdin_lines)

    executor = PythonExecutor()
    result = executor.execute(body.code, stdin=stdin)

    db.add(
        RunHistory(
            exercise_id=body.exercise_id,
            code=body.code,
            passed=None,
            stdout=result.stdout,
            stderr=result.stderr,
        )
    )
    db.commit()

    if result.timed_out:
        raise HTTPException(
            status_code=408,
            detail="Code exceeded the 5 second limit.",
        )

    return RunResponse(
        stdout=result.stdout,
        stderr=result.stderr,
        exit_code=result.exit_code,
        duration_ms=result.duration_ms,
        timed_out=result.timed_out,
    )


@router.post("/execute/check", response_model=CheckResponse)
def check_code(
    body: CheckRequest,
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> CheckResponse:
    try:
        exercise = loader.load_exercise(body.exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    stdin = _resolve_stdin("", exercise.requires_input, exercise.stdin_lines)
    progress = ProgressService(db, loader)
    progress.record_check_attempt(body.exercise_id)

    outcome = GradingService().grade_exercise(exercise, body.code, stdin=stdin)

    db.add(
        RunHistory(
            exercise_id=body.exercise_id,
            code=body.code,
            passed=outcome.passed,
            stdout=outcome.stdout,
            stderr=outcome.stderr,
        )
    )
    db.commit()

    if outcome.passed:
        progress.mark_complete(body.exercise_id)

    return CheckResponse(
        passed=outcome.passed,
        stdout=outcome.stdout,
        stderr=outcome.stderr,
        exit_code=outcome.exit_code,
        duration_ms=outcome.duration_ms,
        timed_out=outcome.timed_out,
        feedback=outcome.feedback,
        tests_run=outcome.tests_run,
        tests_passed=outcome.tests_passed,
        expected=outcome.expected,
        actual=outcome.actual,
        hint=outcome.hint,
    )