import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { getProgress } from '../api/client'
import { ChapterCard } from '../components/Progress/ChapterCard'
import { useCourse } from '../hooks/useCourse'
import { findNextExercise } from '../lib/findNextExercise'
import './ProgressPage.css'

export function ProgressPage() {
  const { data: progress, isLoading: progressLoading } = useQuery({
    queryKey: ['progress'],
    queryFn: getProgress,
  })
  const { data: course, isLoading: courseLoading } = useCourse()

  if (progressLoading || courseLoading) {
    return <div className="progress-page progress-page--loading">Loading progress…</div>
  }

  if (!progress || !course) {
    return <div className="progress-page progress-page--error">Could not load progress</div>
  }

  const next = findNextExercise(course)
  const progressByChapter = new Map(progress.chapters.map((ch) => [ch.chapter_id, ch]))

  const chaptersWithExercises =
    course.parts
      .flatMap((part) => part.chapters)
      .filter((chapter) => !chapter.coming_soon && chapter.exercises.length > 0) ?? []

  return (
    <div className="progress-page">
      <header className="progress-page__header">
        <h1>Your Progress</h1>
        <p className="progress-page__subtitle">Track completion across Part I exercises</p>
      </header>

      <div className="progress-page__summary card">
        <div className="progress-page__stat">
          <span className="progress-page__stat-value">{progress.completed}</span>
          <span className="progress-page__stat-label">Completed</span>
        </div>
        <div className="progress-page__stat">
          <span className="progress-page__stat-value">{progress.remaining}</span>
          <span className="progress-page__stat-label">Remaining</span>
        </div>
        <div className="progress-page__stat">
          <span className="progress-page__stat-value">{progress.total_exercises}</span>
          <span className="progress-page__stat-label">Total</span>
        </div>
      </div>

      {next && (
        <section className="progress-page__next card">
          <h2>Next up</h2>
          <p>
            Exercise {next.id}: {next.title}
          </p>
          <Link className="btn btn-primary" to={`/exercise/${next.id}`}>
            Continue
          </Link>
        </section>
      )}

      <div className="progress-page__chapters">
        {chaptersWithExercises.map((chapter) => (
          <ChapterCard
            key={chapter.id}
            chapter={chapter}
            progress={progressByChapter.get(chapter.id)}
          />
        ))}
      </div>
    </div>
  )
}