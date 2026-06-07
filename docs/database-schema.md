# Python Crash Course Web App — Database Schema

## SQLite (runtime)

Database file: `data/app.db` (auto-created on startup, gitignored)

### exercise_progress

| Column | Type | Notes |
|--------|------|-------|
| exercise_id | TEXT PK | e.g. `2-1` |
| saved_code | TEXT | User's draft code |
| completed | BOOLEAN | Default false |
| completed_at | TIMESTAMP | Set on completion |
| last_visited | TIMESTAMP | Updated on view/save |
| attempt_count | INTEGER | Incremented on check (F6) |

### run_history

| Column | Type | Notes |
|--------|------|-------|
| id | INTEGER PK | Auto-increment |
| exercise_id | TEXT | |
| code | TEXT | Submitted code snapshot |
| passed | BOOLEAN | Null for run-only |
| stdout | TEXT | |
| stderr | TEXT | |
| created_at | TIMESTAMP | |

### app_state

| Column | Type | Notes |
|--------|------|-------|
| key | TEXT PK | e.g. `last_exercise_id` |
| value | TEXT | |

## Content JSON (read-only)

### course.json

```
Course → Part[] → Chapter[] → ExerciseRef[]
```

### content/exercises/{id}.json

Exercise prompt, starter code, grader reference. See `docs/technical-design.md` §3.1.

### content/chapters/ch{NN}.json

Chapter sections with `body_md` for the chapter reader.