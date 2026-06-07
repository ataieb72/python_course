from app.models import ExerciseProgress


def test_post_check_pass_marks_complete(client) -> None:
    code = 'message = "Hello Python world!"\nprint(message)'
    response = client.post(
        "/api/v1/execute/check",
        json={"code": code, "exercise_id": "1-2"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["passed"] is True
    assert "Correct" in data["feedback"]

    exercise = client.get("/api/v1/exercises/1-2").json()
    assert exercise["completed"] is True


def test_post_check_fail_does_not_mark_complete(client) -> None:
    response = client.post(
        "/api/v1/execute/check",
        json={"code": 'print("wrong")', "exercise_id": "1-2"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["passed"] is False

    exercise = client.get("/api/v1/exercises/1-2").json()
    assert exercise["completed"] is False


def test_post_check_increments_attempt_count(client, db_session) -> None:
    client.post(
        "/api/v1/execute/check",
        json={"code": 'print("x")', "exercise_id": "2-1"},
    )
    client.post(
        "/api/v1/execute/check",
        json={"code": 'print("y")', "exercise_id": "2-1"},
    )

    row = db_session.get(ExerciseProgress, "2-1")
    assert row is not None
    assert row.attempt_count == 2