import json
from functools import lru_cache
from pathlib import Path

from app.schemas.content import Chapter, Course, Exercise


class ContentNotFoundError(Exception):
    pass


class ContentLoader:
    def __init__(self, content_dir: Path) -> None:
        self.content_dir = content_dir

    @lru_cache(maxsize=1)
    def load_course(self) -> Course:
        path = self.content_dir / "course.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        return Course.model_validate(data)

    def load_exercise(self, exercise_id: str) -> Exercise:
        path = self.content_dir / "exercises" / f"{exercise_id}.json"
        if not path.exists():
            raise ContentNotFoundError(f"Exercise {exercise_id} not found")
        data = json.loads(path.read_text(encoding="utf-8"))
        return Exercise.model_validate(data)

    def load_chapter(self, chapter_id: int) -> Chapter:
        path = self.content_dir / "chapters" / f"ch{chapter_id:02d}.json"
        if not path.exists():
            raise ContentNotFoundError(f"Chapter {chapter_id} not found")
        data = json.loads(path.read_text(encoding="utf-8"))
        return Chapter.model_validate(data)

    def list_exercise_ids(self) -> list[str]:
        ids: list[str] = []
        for part in self.load_course().parts:
            for chapter in part.chapters:
                for exercise in chapter.exercises:
                    ids.append(exercise.id)
        return ids

    def get_chapter_exercise_ids(self, chapter_id: int) -> list[str]:
        for part in self.load_course().parts:
            for chapter in part.chapters:
                if chapter.id == chapter_id:
                    return [exercise.id for exercise in chapter.exercises]
        raise ContentNotFoundError(f"Chapter {chapter_id} not found")