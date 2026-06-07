"""End-to-end API smoke test: Run → Check fail → Check pass → complete."""

CORRECT_2_1 = 'message = "Hi"\nprint(message)'
WRONG_2_1 = 'print("wrong")'


def test_happy_path_run_check_complete(client) -> None:
    run_response = client.post(
        "/api/v1/execute/run",
        json={"code": CORRECT_2_1, "exercise_id": "2-1"},
    )
    assert run_response.status_code == 200
    run_data = run_response.json()
    assert "Hi" in run_data["stdout"]
    assert run_data["exit_code"] == 0

    fail_response = client.post(
        "/api/v1/execute/check",
        json={"code": WRONG_2_1, "exercise_id": "2-1"},
    )
    assert fail_response.status_code == 200
    fail_data = fail_response.json()
    assert fail_data["passed"] is False
    assert fail_data["feedback"]

    pass_response = client.post(
        "/api/v1/execute/check",
        json={"code": CORRECT_2_1, "exercise_id": "2-1"},
    )
    assert pass_response.status_code == 200
    pass_data = pass_response.json()
    assert pass_data["passed"] is True

    exercise = client.get("/api/v1/exercises/2-1").json()
    assert exercise["completed"] is True

    progress = client.get("/api/v1/progress").json()
    assert progress["completed"] >= 1

    course = client.get("/api/v1/course").json()
    ch2 = next(ch for part in course["parts"] for ch in part["chapters"] if ch["id"] == 2)
    ex_2_1 = next(ex for ex in ch2["exercises"] if ex["id"] == "2-1")
    assert ex_2_1["completed"] is True