"""Extract course content from pythoncrashcourse.pdf into content/ JSON files."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "pythoncrashcourse.pdf"
CONTENT_DIR = ROOT / "content"

CHAPTER_TOC_RE = re.compile(
    r"Chapter\s+(\d+):\s+(.+?)(?:\s*\.+\s*(\d+))?(?:\n|$)",
    re.IGNORECASE,
)
EXERCISE_ID_RE = r"\d+\s*-\s*\d+"
EXERCISE_DOT = r"\s*\.\s+"
EXERCISE_RE = re.compile(
    rf"(?:^|\n)(?P<id>{EXERCISE_ID_RE}){EXERCISE_DOT}(?P<title>[^:]+):\s*(?P<body>.+?)"
    rf"(?=\n{EXERCISE_ID_RE}{EXERCISE_DOT}[^:]+:|\nTry It Yourself|\nsummary\b|$)",
    re.IGNORECASE | re.DOTALL,
)

UNITTEST_EXERCISES = frozenset({"11-1", "11-2", "11-3"})
RUNNING_HEADER_RES = [
    re.compile(r"^Getting Started\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Variables and Simple Data Types\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Introducing Lists\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Working with Lists\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^if Statements\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Dictionaries\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^User Input and while Loops\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Functions\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Classes\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Files and Exceptions\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Testing Your Code\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^\d+\s+Chapter\s+\d+\s*$", re.MULTILINE),
    re.compile(r"^Chapter\s+\d+\s*$", re.MULTILINE),
]

INPUT_EXERCISES: dict[str, list[str]] = {
    "7-1": ["Subaru"],
    "7-2": ["8"],
    "7-3": ["10"],
    "7-4": ["pepperoni", "mushrooms", "quit"],
    "7-5": ["12", "3", "quit"],
    "7-6": ["yes", "no", "quit"],
    "7-10": ["Hawaii", "quit"],
    "8-8": ["The Beatles", "Abbey Road", "quit"],
    "10-3": ["Ada"],
    "10-4": ["Alice", "quit"],
    "10-5": ["I love Python", "quit"],
    "10-6": ["5", "3"],
    "10-7": ["10", "5", "q"],
    "10-11": ["42"],
    "10-12": ["7"],
    "10-13": ["yes"],
}
WORD_FIXES = {
    "t ry It y ourself": "Try It Yourself",
    "t ry It Yourself": "Try It Yourself",
    "r unning": "running",
    "o perating": "operating",
    "troubleshooting Installation Issues": "Troubleshooting Installation Issues",
    "n umbers": "numbers",
    "the z en of Python": "The Zen of Python",
    "what r eally happens when you r un hello_world.py": (
        "What Really Happens When You Run hello_world.py"
    ),
    "Var IaB les": "Variables",
    "sI mPle Data t y Pes": "Simple Data Types",
    "g ett Ing s tarte D": "Getting Started",
    "http:/ /": "http://",
    "descrip -": "descrip-",
    "tech -": "tech-",
    "vari -": "vari-",
    "state-": "state-",
    "charac -": "charac-",
    "pro -": "pro-",
    "fig -": "fig-",
    "designed to properly manage decimal numbers so numbers \nbehave": (
        "designed to properly manage decimal numbers so numbers behave"
    ),
}


@dataclass(frozen=True)
class ChapterMeta:
    id: int
    title: str
    book_page: int | None = None


@dataclass(frozen=True)
class ExerciseBlock:
    id: str
    title: str
    body: str
    pdf_page: int | None = None


def strip_page_artifacts(text: str) -> str:
    cleaned = text
    for pattern in RUNNING_HEADER_RES:
        cleaned = pattern.sub("", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def normalize_pdf_text(text: str) -> str:
    result = text
    for old, new in WORD_FIXES.items():
        result = result.replace(old, new)
    result = strip_page_artifacts(result)
    result = re.sub(r"[ \t]+\n", "\n", result)
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result.strip()


def detect_chapter_boundaries(toc_text: str) -> list[ChapterMeta]:
    chapters: list[ChapterMeta] = []
    for match in CHAPTER_TOC_RE.finditer(toc_text):
        chapter_id = int(match.group(1))
        title = re.sub(r"\s+", " ", match.group(2)).strip(" .")
        book_page = int(match.group(3)) if match.group(3) else None
        if 1 <= chapter_id <= 20:
            chapters.append(ChapterMeta(id=chapter_id, title=title, book_page=book_page))
    deduped: dict[int, ChapterMeta] = {}
    for chapter in chapters:
        deduped[chapter.id] = chapter
    return [deduped[key] for key in sorted(deduped)]


def normalize_exercise_id(raw_id: str) -> str:
    return re.sub(r"\s+", "", raw_id)


EXERCISE_BODY_STOP_RE = re.compile(
    r"\n(?:organizing a l ist|"
    r"Sorting a List Permanently|"
    r"Looping Through an Entire List|"
    r"Making Numerical Lists|"
    r"Using if-elif-else Chains|"
    r"n esting|"
    r"Introducing while loops|"
    r"using a while loop with l ists|"
    r"r eturn Values|"
    r"Passing a list|"
    r"storing your functions in modules|"
    r"styling functions|"
    r"l ooping through a dictionary|"
    r"Passing arguments|"
    r"Passing an arbitrary n umber of arguments|"
    r"Introducing Lists\s+\d+|"
    r"Working with Lists\s+\d+|"
    r"if Statements\s+\d+|"
    r"Dictionaries\s+\d+|"
    r"User Input and while Loops\s+\d+|"
    r"Functions\s+\d+|"
    r"working with Classes and Instances|"
    r"Classes\s+\d+|"
    r"Inheritance|"
    r"Importing Classes|"
    r"Files and Exceptions\s+\d+|"
    r"Exceptions are handled with|"
    r"Reading an Entire File|"
    r"Storing Data with JSON|"
    r"testing a Class|"
    r"Testing Your Code\s+\d+|"
    r"A Variety of Assert Methods)",
    re.IGNORECASE,
)


def trim_exercise_body(body: str) -> str:
    match = EXERCISE_BODY_STOP_RE.search(body)
    if match:
        body = body[: match.start()]
    note_match = re.search(r"\nnote\s+", body, re.IGNORECASE)
    if note_match:
        body = body[: note_match.start()]
    return body.strip()


def detect_exercise_headers(text: str) -> list[ExerciseBlock]:
    exercises: list[ExerciseBlock] = []
    for match in EXERCISE_RE.finditer(text):
        exercise_id = normalize_exercise_id(match.group("id"))
        title = match.group("title").strip()
        body = trim_exercise_body(normalize_pdf_text(match.group("body")))
        exercises.append(ExerciseBlock(id=exercise_id, title=title, body=body))
    return exercises


def read_pdf_pages(pdf_path: Path) -> list[tuple[int, str]]:
    reader = PdfReader(str(pdf_path))
    pages: list[tuple[int, str]] = []
    for index, page in enumerate(reader.pages):
        pages.append((index + 1, page.extract_text() or ""))
    return pages


def extract_toc_text(pages: list[tuple[int, str]]) -> str:
    chunks = []
    for page_num, text in pages[:15]:
        if "Chapter 1:" in text or "Brief Contents" in text or "Contents in Detail" in text:
            chunks.append(text)
    return "\n".join(chunks)


def compute_pdf_offset(pages: list[tuple[int, str]], chapters: list[ChapterMeta]) -> int:
    chapter_one = next((chapter for chapter in chapters if chapter.id == 1 and chapter.book_page), None)
    if chapter_one is None:
        return 33
    marker = re.compile(r"run your first Python\s+program", re.IGNORECASE)
    for page_num, text in pages:
        if marker.search(text):
            return page_num - chapter_one.book_page
    return 33


def find_chapter_page_ranges(
    pages: list[tuple[int, str]],
    chapters: list[ChapterMeta],
) -> dict[int, tuple[int, int]]:
    offset = compute_pdf_offset(pages, chapters)
    ordered = [chapter for chapter in sorted(chapters, key=lambda c: c.id) if chapter.book_page]
    total_pages = pages[-1][0]
    ranges: dict[int, tuple[int, int]] = {}
    for index, chapter in enumerate(ordered):
        start = chapter.book_page + offset
        next_chapter = ordered[index + 1] if index + 1 < len(ordered) else None
        end = (next_chapter.book_page + offset - 1) if next_chapter else total_pages
        ranges[chapter.id] = (start, end)
    return ranges


def chapter_text_for_range(pages: list[tuple[int, str]], start: int, end: int) -> str:
    chunks = []
    for page_num, text in pages:
        if start <= page_num <= end:
            chunks.append(normalize_pdf_text(text))
    return "\n\n".join(chunks)


CHAPTER_SECTION_MARKERS: dict[int, list[tuple[str, str]]] = {
    1: [
        ("setup", "Python 2 and Python 3"),
        ("hello-world", "Running the Hello World Program"),
        ("terminal", "Running Python Programs from a Terminal"),
        ("exercises", "Try It Yourself"),
    ],
    2: [
        ("intro", "what really happens when you run hello_world.py"),
        ("variables", "Naming and Using Variables"),
        ("strings", "Changing Case in a String with Methods"),
        ("numbers", "Integers\nYou can add"),
        ("comments", "How Do You Write Comments"),
        ("zen", "For a long time, the programming language Perl"),
        ("exercises", "Try It Yourself"),
    ],
    3: [
        ("intro", "what Is a l ist"),
        ("accessing", "Accessing Elements in a List"),
        ("modifying", "Modifying Elements in a List"),
        ("adding", "Adding Elements to a List"),
        ("removing", "Removing Elements from a List"),
        ("organizing", "Sorting a List Permanently"),
        ("exercises", "Try It Yourself"),
    ],
    4: [
        ("looping", "Looping Through an Entire List"),
        ("indentation", "Avoiding Indentation Errors"),
        ("numerical", "Making Numerical Lists"),
        ("slices", "Working with Part of a List"),
        ("copying", "Copying a List"),
        ("exercises", "Try It Yourself"),
    ],
    5: [
        ("conditionals", "A Simple if Statement"),
        ("if-else", "if-else Statements"),
        ("elif", "Using if-elif-else Chains"),
        ("exercises", "Try It Yourself"),
    ],
    6: [
        ("intro", "Accessing Values in a Dictionary"),
        ("modifying", "Modifying Values in a Dictionary"),
        ("looping", "Looping Through All Key-Value Pairs"),
        ("nesting", "n esting"),
        ("exercises", "Try It Yourself"),
    ],
    7: [
        ("input-basics", "how the input() function works"),
        ("prompts", "Writing Clear Prompts"),
        ("numerical", "Using int() to Accept Numerical Input"),
        ("while-loops", "Introducing while loops"),
        ("while-lists", "using a while loop with l ists"),
        ("exercises", "Try It Yourself"),
    ],
    8: [
        ("intro", "Passing Information to a Function"),
        ("arguments", "Positional Arguments"),
        ("return-values", "r eturn Values"),
        ("modules", "storing your functions in modules"),
        ("exercises", "Try It Yourself"),
    ],
    9: [
        ("intro", "Creating and using a Class"),
        ("instances", "Making an Instance from a Class"),
        ("inheritance", "The __init__() Method for a Child Class"),
        ("importing", "Importing Classes"),
        ("exercises", "Try It Yourself"),
    ],
    10: [
        ("reading", "Reading an Entire File"),
        ("writing", "Writing to an Empty File"),
        ("exceptions", "Exceptions are handled with"),
        ("json", "Storing Data with JSON"),
        ("exercises", "Try It Yourself"),
    ],
    11: [
        ("intro", "A test case"),
        ("unittest", "testing a Class"),
        ("exercises", "Try It Yourself"),
    ],
}


def split_chapter_sections(chapter_id: int, text: str) -> list[dict[str, str]]:
    markers = CHAPTER_SECTION_MARKERS.get(chapter_id, [])
    if not markers:
        return [{"id": "overview", "title": "Overview", "type": "reading", "body_md": text[:4000]}]

    positions: list[tuple[int, str, str]] = []
    for section_id, marker in markers:
        match = re.search(re.escape(marker), text, re.IGNORECASE)
        if match:
            positions.append((match.start(), section_id, marker))

    if not positions:
        return [{"id": "overview", "title": "Overview", "type": "reading", "body_md": text[:6000]}]

    positions.sort(key=lambda item: item[0])
    sections: list[dict[str, str]] = []
    for index, (start, section_id, marker) in enumerate(positions):
        end = positions[index + 1][0] if index + 1 < len(positions) else len(text)
        body = text[start:end].strip()
        body = re.sub(rf"^{re.escape(marker)}.*?\n", "", body, count=1, flags=re.IGNORECASE).strip()
        if section_id == "exercises":
            body = re.split(r"\d+-\d+\.\s+", body, maxsplit=1)[0].strip()
        sections.append(
            {
                "id": section_id,
                "title": marker,
                "type": "reading",
                "body_md": body,
            }
        )
    return sections


def exercise_prompt_md(block: ExerciseBlock) -> str:
    paragraphs = [p.strip() for p in block.body.split("\n\n") if p.strip()]
    body = "\n\n".join(paragraphs)
    return f"## Exercise {block.id}: {block.title}\n\n{body}"


def load_existing_exercise(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def _exercises_for_chapter(exercises: list[ExerciseBlock], chapter_id: int) -> list[ExerciseBlock]:
    prefix = f"{chapter_id}-"
    return [exercise for exercise in exercises if exercise.id.startswith(prefix)]


def write_course_json(
    chapters: list[ChapterMeta],
    chapter_exercises: dict[int, list[ExerciseBlock]],
    extracted_ids: set[int],
) -> None:
    course_path = CONTENT_DIR / "course.json"
    existing = json.loads(course_path.read_text(encoding="utf-8")) if course_path.exists() else {"parts": []}
    existing_chapters: dict[int, dict] = {}
    for part in existing.get("parts", []):
        for chapter in part.get("chapters", []):
            existing_chapters[chapter["id"]] = chapter

    part1_chapters = []
    for chapter in chapters:
        if chapter.id > 11:
            continue
        if chapter.id in extracted_ids:
            exercises = _exercises_for_chapter(chapter_exercises.get(chapter.id, []), chapter.id)
            exercise_entries = [
                {"id": ex.id, "title": ex.title, "order": int(ex.id.split("-")[1])}
                for ex in exercises
            ]
        else:
            exercise_entries = existing_chapters.get(chapter.id, {}).get("exercises", [])
        part1_chapters.append(
            {
                "id": chapter.id,
                "title": chapter.title,
                "order": chapter.id,
                "exercises": exercise_entries,
            }
        )

    part2_extracted = any(ch_id >= 12 for ch_id in extracted_ids)
    part2_chapters = []
    for chapter in chapters:
        if chapter.id < 12:
            continue
        if chapter.id in extracted_ids:
            exercises = _exercises_for_chapter(chapter_exercises.get(chapter.id, []), chapter.id)
            exercise_entries = [
                {"id": ex.id, "title": ex.title, "order": int(ex.id.split("-")[1])}
                for ex in exercises
            ]
        else:
            exercise_entries = existing_chapters.get(chapter.id, {}).get("exercises", [])
        part2_chapters.append(
            {
                "id": chapter.id,
                "title": chapter.title,
                "order": chapter.id,
                "exercises": exercise_entries,
            }
        )

    part2_payload: dict = {
        "id": "part-2",
        "title": "Projects",
        "order": 2,
        "chapters": part2_chapters,
    }
    if not part2_extracted:
        existing_part2 = next((p for p in existing.get("parts", []) if p.get("id") == "part-2"), {})
        part2_payload["coming_soon"] = existing_part2.get("coming_soon", True)
    else:
        part2_payload["coming_soon"] = False

    course = {
        "parts": [
            {
                "id": "part-1",
                "title": "Basics",
                "order": 1,
                "chapters": part1_chapters,
            },
            part2_payload,
        ]
    }
    course_path.write_text(json.dumps(course, indent=2) + "\n", encoding="utf-8")


def write_chapter_json(chapter: ChapterMeta, sections: list[dict[str, str]], pdf_page: int | None) -> None:
    payload = {
        "id": chapter.id,
        "title": chapter.title,
        "pdf_page": pdf_page,
        "sections": sections,
    }
    path = CONTENT_DIR / "chapters" / f"ch{chapter.id:02d}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def write_exercise_json(block: ExerciseBlock, chapter: ChapterMeta, pdf_page: int | None) -> None:
    path = CONTENT_DIR / "exercises" / f"{block.id}.json"
    existing = load_existing_exercise(path)
    chapter_dir = f"ch{chapter.id:02d}"
    grader_path = f"graders/{chapter_dir}/ex_{block.id.replace('-', '_')}.py"
    payload = {
        "id": block.id,
        "chapter_id": chapter.id,
        "chapter_title": chapter.title,
        "title": block.title,
        "prompt_md": exercise_prompt_md(block),
        "starter_code": existing.get("starter_code", "# Write your code here\n"),
        "grader": {
            "type": "module",
            "path": grader_path,
            **({"style": "unittest"} if block.id in UNITTEST_EXERCISES else {}),
        },
        "hints": existing.get("hints", []),
        "requires_input": block.id in INPUT_EXERCISES,
        "stdin_lines": INPUT_EXERCISES.get(block.id, existing.get("stdin_lines", [])),
        "pdf_page": pdf_page,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def extract_chapters(chapter_ids: list[int], pdf_path: Path = PDF_PATH) -> None:
    pages = read_pdf_pages(pdf_path)
    toc_text = extract_toc_text(pages)
    chapters = detect_chapter_boundaries(toc_text)
    ranges = find_chapter_page_ranges(pages, chapters)
    chapter_map = {chapter.id: chapter for chapter in chapters}
    chapter_exercises: dict[int, list[ExerciseBlock]] = {}

    for chapter_id in chapter_ids:
        chapter = chapter_map.get(chapter_id)
        if chapter is None or chapter_id not in ranges:
            raise ValueError(f"Could not locate chapter {chapter_id} in PDF")
        start, end = ranges[chapter_id]
        text = chapter_text_for_range(pages, start, end)
        exercises = _exercises_for_chapter(detect_exercise_headers(text), chapter_id)
        chapter_exercises[chapter_id] = exercises
        sections = split_chapter_sections(chapter_id, text)
        write_chapter_json(chapter, sections, start)
        for block in exercises:
            write_exercise_json(block, chapter, start)

    write_course_json(chapters, chapter_exercises, set(chapter_ids))


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract Python Crash Course content from PDF")
    parser.add_argument(
        "--chapters",
        nargs="+",
        type=int,
        default=[1, 2],
        help="Chapter numbers to extract (default: 1 2)",
    )
    parser.add_argument("--pdf", type=Path, default=PDF_PATH, help="Path to PDF file")
    args = parser.parse_args()
    extract_chapters(args.chapters, args.pdf)
    print(f"Extracted chapters: {', '.join(str(c) for c in args.chapters)}")


if __name__ == "__main__":
    main()