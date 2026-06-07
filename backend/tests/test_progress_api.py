def test_put_code_saves_and_retrieves(client) -> None:
    code = "print('saved')"
    save = client.put("/api/v1/exercises/1-1/code", json={"code": code})
    assert save.status_code == 200
    exercise = client.get("/api/v1/exercises/1-1")
    assert exercise.json()["saved_code"] == code


def test_post_complete_marks_exercise_done(client) -> None:
    client.post("/api/v1/exercises/1-3/complete")
    exercise = client.get("/api/v1/exercises/1-3")
    assert exercise.json()["completed"] is True
    course = client.get("/api/v1/course")
    assert course.json()["stats"]["completed"] >= 1


def test_get_progress_last_returns_recent(client) -> None:
    client.get("/api/v1/exercises/2-5")
    response = client.get("/api/v1/progress/last")
    assert response.status_code == 200
    data = response.json()
    assert data["exercise_id"] == "2-5"
    assert data["title"] == "Famous Quote"


def test_get_progress_summary(client) -> None:
    client.post("/api/v1/exercises/1-1/complete")
    response = client.get("/api/v1/progress")
    assert response.status_code == 200
    data = response.json()
    assert data["total_exercises"] == 179
    assert data["completed"] >= 1