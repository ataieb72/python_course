from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_content_loader
from app.schemas.content import (
    ChapterResponse,
    CourseResponse,
    ExerciseDetailResponse,
    ExerciseNavigationResponse,
)
from app.services.content_loader import ContentLoader, ContentNotFoundError
from app.services.progress_service import ProgressService

router = APIRouter(tags=["content"])


@router.get("/course", response_model=CourseResponse)
def get_course(
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> CourseResponse:
    service = ProgressService(db, loader)
    return service.build_course_response()


@router.get("/chapters/{chapter_id}", response_model=ChapterResponse)
def get_chapter(
    chapter_id: int,
    loader: ContentLoader = Depends(get_content_loader),
) -> ChapterResponse:
    try:
        chapter = loader.load_chapter(chapter_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return ChapterResponse(id=chapter.id, title=chapter.title, sections=chapter.sections)


@router.get("/exercises/{exercise_id}", response_model=ExerciseDetailResponse)
def get_exercise(
    exercise_id: str,
    db: Session = Depends(get_db),
    loader: ContentLoader = Depends(get_content_loader),
) -> ExerciseDetailResponse:
    try:
        exercise = loader.load_exercise(exercise_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    service = ProgressService(db, loader)
    progress = service.touch_exercise(exercise_id)
    saved_code = progress.saved_code or exercise.starter_code

    return ExerciseDetailResponse(
        id=exercise.id,
        chapter_id=exercise.chapter_id,
        chapter_title=exercise.chapter_title,
        title=exercise.title,
        prompt_md=exercise.prompt_md,
        starter_code=exercise.starter_code,
        saved_code=saved_code,
        requires_input=exercise.requires_input,
        completed=progress.completed,
        hints=exercise.hints,
        last_run_at=None,
    )


@router.get("/exercises/{exercise_id}/navigation", response_model=ExerciseNavigationResponse)
def get_exercise_navigation(
    exercise_id: str,
    loader: ContentLoader = Depends(get_content_loader),
) -> ExerciseNavigationResponse:
    try:
        exercise = loader.load_exercise(exercise_id)
        exercise_ids = loader.get_chapter_exercise_ids(exercise.chapter_id)
    except ContentNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    if exercise_id not in exercise_ids:
        raise HTTPException(status_code=404, detail=f"Exercise {exercise_id} not found")

    index = exercise_ids.index(exercise_id)
    previous_id = exercise_ids[index - 1] if index > 0 else None
    next_id = exercise_ids[index + 1] if index < len(exercise_ids) - 1 else None

    return ExerciseNavigationResponse(
        previous_id=previous_id,
        next_id=next_id,
        chapter_id=exercise.chapter_id,
    )