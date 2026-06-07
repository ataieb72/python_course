from pydantic import BaseModel, Field


class RunRequest(BaseModel):
    code: str = Field(min_length=1)
    exercise_id: str
    stdin: str = ""


class RunResponse(BaseModel):
    stdout: str
    stderr: str
    exit_code: int
    duration_ms: int
    timed_out: bool


class CheckRequest(BaseModel):
    code: str = Field(min_length=1)
    exercise_id: str


class CheckResponse(BaseModel):
    passed: bool
    stdout: str
    stderr: str
    exit_code: int
    duration_ms: int
    timed_out: bool = False
    feedback: str
    tests_run: int = 1
    tests_passed: int
    expected: str | None = None
    actual: str | None = None
    hint: str | None = None