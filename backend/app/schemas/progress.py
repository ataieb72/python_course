from pydantic import BaseModel, Field


class SaveCodeRequest(BaseModel):
    code: str


class ChapterProgress(BaseModel):
    chapter_id: int
    title: str
    total: int
    completed: int
    completion_percent: int


class ProgressResponse(BaseModel):
    total_exercises: int
    completed: int
    in_progress: int
    remaining: int
    chapters: list[ChapterProgress] = Field(default_factory=list)


class LastExerciseResponse(BaseModel):
    exercise_id: str | None
    title: str | None
    chapter_id: int | None
    visited_at: str | None