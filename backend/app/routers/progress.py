from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_content_loader
from app.schemas.progress import LastExerciseResponse, ProgressResponse, SaveCodeRequest
from app.services.content_loader import ContentLoader, ContentNotFoundError
from app.services.progress_service import ProgressService

router = APIRouter(tags=["progress"])


@router.get("/progress", response_model=ProgressResponse)
def get_progress(
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> ProgressResponse:
    course = ProgressService(db, loader).build_course_response()
    in_progress = 0
    chapters = []
    for part in course.parts:
        for chapter in part.chapters:
            if part.coming_soon:
                continue
            done = sum(1 for ex in chapter.exercises if ex.completed)
            total = len(chapter.exercises)
            chapters.append(
                {
                    "chapter_id": chapter.id,
                    "title": chapter.title,
                    "total": total,
                    "completed": done,
                    "completion_percent": chapter.completion_percent,
                }
            )
    remaining = course.stats.total_exercises - course.stats.completed - in_progress
    return ProgressResponse(
        total_exercises=course.stats.total_exercises,
        completed=course.stats.completed,
        in_progress=in_progress,
        remaining=remaining,
        chapters=chapters,
    )


@router.get("/progress/last", response_model=LastExerciseResponse)
def get_last_progress(
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> LastExerciseResponse:
    service = ProgressService(db, loader)
    exercise_id, visited_at = service.get_last_exercise()
    if exercise_id is None:
        return LastExerciseResponse(
            exercise_id=None,
            title=None,
            chapter_id=None,
            visited_at=None,
        )
    try:
        exercise = loader.load_exercise(exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return LastExerciseResponse(
        exercise_id=exercise_id,
        title=exercise.title,
        chapter_id=exercise.chapter_id,
        visited_at=visited_at.isoformat() if visited_at else None,
    )


@router.put("/exercises/{exercise_id}/code")
def save_exercise_code(
    exercise_id: str,
    body: SaveCodeRequest,
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> dict[str, str]:
    try:
        loader.load_exercise(exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    ProgressService(db, loader).save_code(exercise_id, body.code)
    return {"status": "saved"}


@router.post("/exercises/{exercise_id}/complete")
def complete_exercise(
    exercise_id: str,
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> dict[str, bool]:
    try:
        loader.load_exercise(exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    ProgressService(db, loader).mark_complete(exercise_id)
    return {"completed": True}