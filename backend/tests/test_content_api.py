def test_get_course_returns_200_with_parts(client) -> None:
    response = client.get("/api/v1/course")
    assert response.status_code == 200
    data = response.json()
    assert "parts" in data
    assert len(data["parts"]) >= 1
    assert data["stats"]["total_exercises"] == 179


def test_get_course_marks_completed_exercises(client) -> None:
    client.post("/api/v1/exercises/2-1/complete")
    response = client.get("/api/v1/course")
    part1 = response.json()["parts"][0]
    chapter2 = next(ch for ch in part1["chapters"] if ch["id"] == 2)
    exercise = next(ex for ex in chapter2["exercises"] if ex["id"] == "2-1")
    assert exercise["completed"] is True


def test_get_exercise_returns_saved_code(client) -> None:
    client.put("/api/v1/exercises/2-1/code", json={"code": "message = 'Hello'\nprint(message)"})
    response = client.get("/api/v1/exercises/2-1")
    assert response.status_code == 200
    assert "Hello" in response.json()["saved_code"]


def test_get_exercise_updates_last_visited(client) -> None:
    client.get("/api/v1/exercises/1-2")
    last = client.get("/api/v1/progress/last")
    assert last.json()["exercise_id"] == "1-2"


def test_get_chapter_returns_sections(client) -> None:
    response = client.get("/api/v1/chapters/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert len(data["sections"]) >= 1


def test_get_exercise_navigation(client) -> None:
    response = client.get("/api/v1/exercises/2-2/navigation")
    assert response.status_code == 200
    data = response.json()
    assert data["previous_id"] == "2-1"
    assert data["next_id"] == "2-3"