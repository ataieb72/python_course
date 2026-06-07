import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import extract_pdf


SAMPLE_TOC = """
Chapter 1: Getting Started . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .3
Chapter 2: Variables and Simple Data Types  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
Chapter 3: Introducing Lists  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .37
"""

SAMPLE_PAGE = """Getting Started    17
4   Chapter 1
t ry It y ourself
1-1. python.org: Explore the Python home page.
1-2. Hello World Typos: Open the hello_world.py file.
"""


def test_strip_page_artifacts() -> None:
    cleaned = extract_pdf.strip_page_artifacts(SAMPLE_PAGE)
    assert "Getting Started    17" not in cleaned
    assert "4   Chapter 1" not in cleaned
    assert "t ry It y ourself" in cleaned


def test_detect_chapter_boundaries() -> None:
    chapters = extract_pdf.detect_chapter_boundaries(SAMPLE_TOC)
    assert [chapter.id for chapter in chapters] == [1, 2, 3]
    assert chapters[0].title == "Getting Started"
    assert chapters[1].book_page == 19


def test_detect_exercise_headers() -> None:
    text = extract_pdf.normalize_pdf_text(SAMPLE_PAGE)
    exercises = extract_pdf.detect_exercise_headers(text)
    assert [ex.id for ex in exercises] == ["1-1", "1-2"]
    assert exercises[0].title == "python.org"
    assert "Explore the Python home page" in exercises[0].body


def test_detect_exercise_headers_with_spaced_id() -> None:
    text = "3 -7. Shrinking Guest List: Start with your program from Exercise 3-6.\n3 -8. Seeing the World: Think of at least five places."
    exercises = extract_pdf.detect_exercise_headers(text)
    assert [ex.id for ex in exercises] == ["3-7", "3-8"]
    assert exercises[0].title == "Shrinking Guest List"


def test_detect_exercise_headers_with_spaced_dot() -> None:
    text = (
        "11-1. City, Country: Write a function for city and country.\n"
        "11-2 . Population: Modify your function to include population.\n"
        "11-3. Employee: Write a class called Employee."
    )
    exercises = extract_pdf.detect_exercise_headers(text)
    assert [ex.id for ex in exercises] == ["11-1", "11-2", "11-3"]