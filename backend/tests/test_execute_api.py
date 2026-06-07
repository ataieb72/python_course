from unittest.mock import patch

from app.models import RunHistory
from app.services.executor import ExecutionResult


def test_post_run_returns_stdout(client) -> None:
    mock_result = ExecutionResult(
        stdout="Hello, World!\n",
        stderr="",
        exit_code=0,
        duration_ms=42,
        timed_out=False,
    )

    with patch("app.routers.execute.PythonExecutor.execute", return_value=mock_result):
        response = client.post(
            "/api/v1/execute/run",
            json={
                "code": "print('Hello, World!')",
                "exercise_id": "2-1",
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert data["stdout"] == "Hello, World!\n"
    assert data["stderr"] == ""
    assert data["exit_code"] == 0
    assert data["duration_ms"] == 42
    assert data["timed_out"] is False


def test_post_run_timeout_returns_408(client) -> None:
    mock_result = ExecutionResult(
        stdout="",
        stderr="",
        exit_code=-1,
        duration_ms=5000,
        timed_out=True,
    )

    with patch("app.routers.execute.PythonExecutor.execute", return_value=mock_result):
        response = client.post(
            "/api/v1/execute/run",
            json={
                "code": "while True: pass",
                "exercise_id": "2-1",
            },
        )

    assert response.status_code == 408
    assert "5 second" in response.json()["detail"]


def test_post_run_logs_run_history(client, db_session) -> None:
    mock_result = ExecutionResult(
        stdout="logged\n",
        stderr="",
        exit_code=0,
        duration_ms=12,
        timed_out=False,
    )

    before = db_session.query(RunHistory).count()

    with patch("app.routers.execute.PythonExecutor.execute", return_value=mock_result):
        response = client.post(
            "/api/v1/execute/run",
            json={"code": "print('logged')", "exercise_id": "2-1"},
        )

    assert response.status_code == 200
    assert db_session.query(RunHistory).count() == before + 1
    row = db_session.query(RunHistory).order_by(RunHistory.id.desc()).first()
    assert row is not None
    assert row.exercise_id == "2-1"
    assert row.stdout == "logged\n"
    assert row.passed is None