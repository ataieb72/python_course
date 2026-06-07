from datetime import datetime, timezone

from app.models import AppState, ExerciseProgress, RunHistory


def test_tables_created_on_init(db_session) -> None:
    from sqlalchemy import inspect

    tables = set(inspect(db_session.get_bind()).get_table_names())
    assert {"exercise_progress", "run_history", "app_state"}.issubset(tables)


def test_exercise_progress_crud(db_session) -> None:
    now = datetime.now(timezone.utc)
    progress = ExerciseProgress(
        exercise_id="2-1",
        saved_code="print('hi')",
        completed=False,
        last_visited=now,
        attempt_count=0,
    )
    db_session.add(progress)
    db_session.commit()

    loaded = db_session.get(ExerciseProgress, "2-1")
    assert loaded is not None
    assert loaded.saved_code == "print('hi')"

    loaded.completed = True
    loaded.completed_at = now
    db_session.commit()

    reloaded = db_session.get(ExerciseProgress, "2-1")
    assert reloaded is not None
    assert reloaded.completed is True


def test_run_history_insert(db_session) -> None:
    entry = RunHistory(
        exercise_id="1-1",
        code="print(1)",
        passed=True,
        stdout="1\n",
        stderr="",
    )
    db_session.add(entry)
    db_session.commit()
    assert db_session.query(RunHistory).count() == 1


def test_app_state_upsert(db_session) -> None:
    state = AppState(key="last_exercise_id", value="2-3")
    db_session.add(state)
    db_session.commit()
    assert db_session.get(AppState, "last_exercise_id").value == "2-3"