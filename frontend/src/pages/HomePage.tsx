import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { getLastExercise, getProgress } from '../api/client'
import { ProgressRing } from '../components/ProgressRing'
import './HomePage.css'

export function HomePage() {
  const progressQuery = useQuery({ queryKey: ['progress'], queryFn: getProgress })
  const lastQuery = useQuery({ queryKey: ['progress', 'last'], queryFn: getLastExercise })

  const progress = progressQuery.data
  const last = lastQuery.data
  const percent =
    progress && progress.total_exercises > 0
      ? Math.round((progress.completed / progress.total_exercises) * 100)
      : 0

  const part1 = progress?.chapters.filter((ch) => ch.chapter_id <= 11) ?? []
  const part2 = progress?.chapters.filter((ch) => ch.chapter_id >= 12) ?? []
  const part1Total = part1.reduce((sum, ch) => sum + ch.total, 0)
  const part1Done = part1.reduce((sum, ch) => sum + ch.completed, 0)
  const part1Percent = part1Total > 0 ? Math.round((part1Done / part1Total) * 100) : 0
  const part2Total = part2.reduce((sum, ch) => sum + ch.total, 0)
  const part2Done = part2.reduce((sum, ch) => sum + ch.completed, 0)
  const part2Percent = part2Total > 0 ? Math.round((part2Done / part2Total) * 100) : 0

  return (
    <div className="home-page">
      <div className="home-hero">
        <h1>Python Crash Course</h1>
        <p>Interactive companion for Eric Matthes&apos; hands-on Python course</p>
      </div>

      {progress && <ProgressRing percent={percent} size="lg" />}

      <div className="card home-card">
        {last?.exercise_id ? (
          <>
            <h2>Continue where you left off</h2>
            <p>
              Exercise {last.exercise_id}: {last.title}
            </p>
            <Link className="btn btn-primary" to={`/exercise/${last.exercise_id}`}>
              Resume
            </Link>
          </>
        ) : (
          <>
            <h2>Welcome!</h2>
            <p>Read the chapter material, then work through exercises in your browser.</p>
            <div className="home-actions">
              <Link className="btn btn-primary" to="/chapter/1">
                Read Chapter 1
              </Link>
              <Link className="btn btn-secondary" to="/exercise/1-1">
                Jump to exercises
              </Link>
            </div>
          </>
        )}
      </div>

      {progress && (
        <div className="home-stats">
          <div className="stat-block card">
            <h3>Part I: Basics</h3>
            <div className="progress-bar">
              <div className="progress-bar-fill" style={{ width: `${part1Percent}%` }} />
            </div>
            <p className="progress-bar-label">
              {part1Done} / {part1Total} exercises
            </p>
          </div>
          <div className="stat-block card">
            <h3>Part II: Projects</h3>
            <div className="progress-bar">
              <div className="progress-bar-fill" style={{ width: `${part2Percent}%` }} />
            </div>
            <p className="progress-bar-label">
              {part2Done} / {part2Total} exercises
            </p>
          </div>
        </div>
      )}

      <Link className="btn btn-secondary" to="/progress">
        View full progress
      </Link>
    </div>
  )
}