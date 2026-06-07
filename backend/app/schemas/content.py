from pydantic import BaseModel, Field


class GraderRef(BaseModel):
    type: str
    path: str = ""
    expected: str | None = None
    contains: list[str] | None = None
    pattern: str | None = None


class ExerciseRef(BaseModel):
    id: str
    title: str
    order: int


class ChapterRef(BaseModel):
    id: int
    title: str
    order: int
    exercises: list[ExerciseRef] = Field(default_factory=list)


class Part(BaseModel):
    id: str
    title: str
    order: int
    coming_soon: bool = False
    chapters: list[ChapterRef] = Field(default_factory=list)


class Course(BaseModel):
    parts: list[Part]


class Section(BaseModel):
    id: str
    title: str
    type: str
    body_md: str


class Chapter(BaseModel):
    id: int
    title: str
    sections: list[Section] = Field(default_factory=list)


class Exercise(BaseModel):
    id: str
    chapter_id: int
    chapter_title: str
    title: str
    prompt_md: str
    starter_code: str
    grader: GraderRef
    hints: list[str] = Field(default_factory=list)
    requires_input: bool = False
    stdin_lines: list[str] = Field(default_factory=list)


class ExerciseSummary(BaseModel):
    id: str
    title: str
    completed: bool = False


class ChapterSummary(BaseModel):
    id: int
    title: str
    exercises: list[ExerciseSummary] = Field(default_factory=list)
    completion_percent: int = 0
    coming_soon: bool = False


class PartSummary(BaseModel):
    id: str
    title: str
    chapters: list[ChapterSummary] = Field(default_factory=list)
    coming_soon: bool = False


class CourseStats(BaseModel):
    total_exercises: int
    completed: int


class CourseResponse(BaseModel):
    parts: list[PartSummary]
    stats: CourseStats


class ExerciseDetailResponse(BaseModel):
    id: str
    chapter_id: int
    chapter_title: str
    title: str
    prompt_md: str
    starter_code: str
    saved_code: str
    requires_input: bool
    completed: bool
    hints: list[str] = Field(default_factory=list)
    last_run_at: str | None = None


class ExerciseNavigationResponse(BaseModel):
    previous_id: str | None
    next_id: str | None
    chapter_id: int


class ChapterResponse(BaseModel):
    id: int
    title: str
    sections: list[Section]