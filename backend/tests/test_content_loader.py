from pathlib import Path

import pytest

from app.config import settings
from app.services.content_loader import ContentLoader, ContentNotFoundError

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def loader() -> ContentLoader:
    return ContentLoader(settings.content_dir)


def test_load_course_returns_parts(loader: ContentLoader) -> None:
    course = loader.load_course()
    assert len(course.parts) >= 1
    assert course.parts[0].id == "part-1"


def test_load_exercise_valid_id_returns_exercise(loader: ContentLoader) -> None:
    exercise = loader.load_exercise("2-1")
    assert exercise.id == "2-1"
    assert exercise.title == "Simple Message"
    assert "prompt_md" in exercise.model_dump()


def test_load_exercise_invalid_id_raises_not_found(loader: ContentLoader) -> None:
    with pytest.raises(ContentNotFoundError):
        loader.load_exercise("99-99")


def test_load_chapter_returns_sections(loader: ContentLoader) -> None:
    chapter = loader.load_chapter(1)
    assert chapter.id == 1
    assert len(chapter.sections) >= 1