import { useState } from 'react'
import { Link } from 'react-router-dom'
import type { ChapterProgress, ChapterSummary } from '../../api/types'
import './ChapterCard.css'

interface ChapterCardProps {
  chapter: ChapterSummary
  progress: ChapterProgress | undefined
}

export function ChapterCard({ chapter, progress }: ChapterCardProps) {
  const [expanded, setExpanded] = useState(false)
  const completed = progress?.completed ?? 0
  const total = progress?.total ?? chapter.exercises.length
  const percent = progress?.completion_percent ?? 0

  if (chapter.coming_soon || chapter.exercises.length === 0) {
    return null
  }

  return (
    <section className="chapter-card card">
      <div className="chapter-card__header">
        <div>
          <h2 className="chapter-card__title">
            Chapter {chapter.id}: {chapter.title}
          </h2>
          <p className="chapter-card__meta">
            {completed} / {total} exercises · {percent}%
          </p>
        </div>
        <button
          type="button"
          className="chapter-card__toggle"
          onClick={() => setExpanded((value) => !value)}
          aria-expanded={expanded}
        >
          {expanded ? 'Hide exercises' : 'Show exercises'}
        </button>
      </div>

      <div className="progress-bar">
        <div className="progress-bar-fill" style={{ width: `${percent}%` }} />
      </div>

      {expanded && (
        <ul className="chapter-card__list">
          {chapter.exercises.map((exercise) => (
            <li key={exercise.id}>
              <Link
                to={`/exercise/${exercise.id}`}
                className={
                  exercise.completed
                    ? 'chapter-card__exercise chapter-card__exercise--done'
                    : 'chapter-card__exercise'
                }
              >
                {exercise.completed ? '✅ ' : '○ '}
                Exercise {exercise.id}: {exercise.title}
              </Link>
            </li>
          ))}
        </ul>
      )}
    </section>
  )
}