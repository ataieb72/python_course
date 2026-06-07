from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import AppState, ExerciseProgress
from app.schemas.content import (
    ChapterSummary,
    CourseResponse,
    CourseStats,
    ExerciseSummary,
    PartSummary,
)
from app.services.content_loader import ContentLoader


def _now() -> datetime:
    return datetime.now(timezone.utc)


class ProgressService:
    def __init__(self, db: Session, loader: ContentLoader) -> None:
        self.db = db
        self.loader = loader

    def _get_progress_map(self) -> dict[str, ExerciseProgress]:
        rows = self.db.query(ExerciseProgress).all()
        return {row.exercise_id: row for row in rows}

    def build_course_response(self) -> CourseResponse:
        progress_map = self._get_progress_map()
        course = self.loader.load_course()
        total = 0
        completed = 0
        parts: list[PartSummary] = []

        for part in course.parts:
            chapter_summaries: list[ChapterSummary] = []
            for chapter in part.chapters:
                exercise_summaries: list[ExerciseSummary] = []
                chapter_completed = 0
                for exercise in chapter.exercises:
                    total += 1
                    is_completed = progress_map.get(exercise.id, None)
                    done = bool(is_completed and is_completed.completed)
                    if done:
                        completed += 1
                        chapter_completed += 1
                    exercise_summaries.append(
                        ExerciseSummary(id=exercise.id, title=exercise.title, completed=done)
                    )
                percent = (
                    round(chapter_completed / len(chapter.exercises) * 100)
                    if chapter.exercises
                    else 0
                )
                chapter_summaries.append(
                    ChapterSummary(
                        id=chapter.id,
                        title=chapter.title,
                        exercises=exercise_summaries,
                        completion_percent=percent,
                        coming_soon=part.coming_soon,
                    )
                )
            parts.append(
                PartSummary(
                    id=part.id,
                    title=part.title,
                    chapters=chapter_summaries,
                    coming_soon=part.coming_soon,
                )
            )

        return CourseResponse(
            parts=parts,
            stats=CourseStats(total_exercises=total, completed=completed),
        )

    def get_or_create_progress(self, exercise_id: str) -> ExerciseProgress:
        row = self.db.get(ExerciseProgress, exercise_id)
        if row is None:
            row = ExerciseProgress(
                exercise_id=exercise_id,
                saved_code="",
                completed=False,
                last_visited=_now(),
                attempt_count=0,
            )
            self.db.add(row)
            self.db.commit()
            self.db.refresh(row)
        return row

    def touch_exercise(self, exercise_id: str) -> ExerciseProgress:
        row = self.get_or_create_progress(exercise_id)
        row.last_visited = _now()
        self._set_last_exercise(exercise_id)
        self.db.commit()
        self.db.refresh(row)
        return row

    def save_code(self, exercise_id: str, code: str) -> ExerciseProgress:
        row = self.get_or_create_progress(exercise_id)
        row.saved_code = code
        row.last_visited = _now()
        self._set_last_exercise(exercise_id)
        self.db.commit()
        self.db.refresh(row)
        return row

    def mark_complete(self, exercise_id: str) -> ExerciseProgress:
        row = self.get_or_create_progress(exercise_id)
        row.completed = True
        row.completed_at = _now()
        row.last_visited = _now()
        self._set_last_exercise(exercise_id)
        self.db.commit()
        self.db.refresh(row)
        return row

    def record_check_attempt(self, exercise_id: str) -> ExerciseProgress:
        row = self.get_or_create_progress(exercise_id)
        row.attempt_count += 1
        row.last_visited = _now()
        self._set_last_exercise(exercise_id)
        self.db.commit()
        self.db.refresh(row)
        return row

    def _set_last_exercise(self, exercise_id: str) -> None:
        state = self.db.get(AppState, "last_exercise_id")
        if state is None:
            state = AppState(key="last_exercise_id", value=exercise_id)
            self.db.add(state)
        else:
            state.value = exercise_id

    def get_last_exercise(self) -> tuple[str | None, datetime | None]:
        state = self.db.get(AppState, "last_exercise_id")
        if state is None:
            return None, None
        progress = self.db.get(ExerciseProgress, state.value)
        visited = progress.last_visited if progress else None
        return state.value, visited