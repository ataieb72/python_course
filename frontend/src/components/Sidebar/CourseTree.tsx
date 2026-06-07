import { useEffect, useState } from 'react'
import { Link, useLocation } from 'react-router-dom'
import type { CourseResponse } from '../../api/types'
import './Sidebar.css'

interface CourseTreeProps {
  course: CourseResponse
  collapsed: boolean
  onNavigate?: () => void
}

function activeChapterId(pathname: string): number | null {
  const match = pathname.match(/^\/chapter\/(\d+)/)
  return match ? Number(match[1]) : null
}

function activeExerciseId(pathname: string): string | undefined {
  if (!pathname.startsWith('/exercise/')) return undefined
  return pathname.split('/')[2]
}

export function CourseTree({ course, collapsed: _collapsed, onNavigate }: CourseTreeProps) {
  const location = useLocation()
  const currentChapterId = activeChapterId(location.pathname)
  const currentExerciseId = activeExerciseId(location.pathname)
  const [expandedParts, setExpandedParts] = useState<Record<string, boolean>>({ 'part-1': true })
  const [expandedChapters, setExpandedChapters] = useState<Record<number, boolean>>({ 1: true, 2: true })

  useEffect(() => {
    if (currentChapterId) {
      setExpandedChapters((prev) => ({ ...prev, [currentChapterId]: true }))
    }
    if (currentExerciseId) {
      const chapterId = Number(currentExerciseId.split('-')[0])
      if (Number.isFinite(chapterId)) {
        setExpandedChapters((prev) => ({ ...prev, [chapterId]: true }))
      }
    }
  }, [currentChapterId, currentExerciseId])

  const togglePart = (partId: string) => {
    setExpandedParts((prev) => ({ ...prev, [partId]: !prev[partId] }))
  }

  const toggleChapter = (chapterId: number) => {
    setExpandedChapters((prev) => ({ ...prev, [chapterId]: !prev[chapterId] }))
  }

  return (
    <div className="course-tree">
      {course.parts.map((part, partIndex) => (
        <div key={part.id} className="part-block">
          <button
            type="button"
            className={`part-title ${part.coming_soon ? 'muted' : ''}`}
            onClick={() => togglePart(part.id)}
            title={part.title}
          >
            <span>{expandedParts[part.id] ? '▾' : '▸'}</span>
            <span className="label">Part {partIndex + 1}: {part.title}</span>
            {part.coming_soon && <span className="badge-soon">Coming soon</span>}
          </button>

          {expandedParts[part.id] &&
            part.chapters.map((chapter) => (
              <div key={chapter.id}>
                <button
                  type="button"
                  className="chapter-title"
                  onClick={() => toggleChapter(chapter.id)}
                  title={chapter.title}
                >
                  <span
                    className={`chapter-dot ${chapter.completion_percent === 100 ? 'complete' : ''}`}
                  />
                  <span>{expandedChapters[chapter.id] ? '▾' : '▸'}</span>
                  <span className="label">Ch {chapter.id}: {chapter.title}</span>
                </button>

                {expandedChapters[chapter.id] && !part.coming_soon && (
                  <>
                    <Link
                      to={`/chapter/${chapter.id}`}
                      onClick={onNavigate}
                      className={`chapter-read-link ${currentChapterId === chapter.id ? 'active' : ''}`}
                      title={`Read Chapter ${chapter.id}`}
                    >
                      <span className="label">📖 Read chapter</span>
                    </Link>
                    {chapter.exercises.map((exercise) => (
                      <Link
                        key={exercise.id}
                        to={`/exercise/${exercise.id}`}
                        onClick={onNavigate}
                        className={`exercise-link ${exercise.id === currentExerciseId ? 'active' : ''} ${exercise.completed ? 'done' : ''}`}
                        title={exercise.title}
                      >
                        <span className="label">
                          {exercise.completed ? '✅ ' : ''}Exercise {exercise.id}: {exercise.title}
                        </span>
                      </Link>
                    ))}
                  </>
                )}
              </div>
            ))}
        </div>
      ))}
    </div>
  )
}