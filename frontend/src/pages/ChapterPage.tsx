import { useQuery } from '@tanstack/react-query'
import { Link, useParams } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import { getChapter } from '../api/client'
import { useCourse } from '../hooks/useCourse'
import './ChapterPage.css'

export function ChapterPage() {
  const { id } = useParams()
  const chapterId = Number(id)
  const { data, isLoading, error } = useQuery({
    queryKey: ['chapter', chapterId],
    queryFn: () => getChapter(chapterId),
    enabled: Number.isFinite(chapterId),
  })
  const { data: course } = useCourse()

  if (isLoading) {
    return <div className="chapter-page chapter-page--loading">Loading chapter…</div>
  }

  if (error || !data) {
    return <div className="chapter-page chapter-page--error">Chapter not found</div>
  }

  const exercises =
    course?.parts
      .flatMap((part) => part.chapters)
      .find((chapter) => chapter.id === data.id)
      ?.exercises ?? []

  const hasThinContent = data.sections.every((section) => section.body_md.trim().length < 120)

  return (
    <article className="chapter-page">
      <header className="chapter-page__header">
        <h1>
          Chapter {data.id}: {data.title}
        </h1>
      </header>

      {hasThinContent && (
        <div className="chapter-page__banner" role="status">
          Some sections are still being extracted from the PDF. Exercise prompts are available
          in the workspace.
        </div>
      )}

      {data.sections.map((section) => (
        <section key={section.id} className="chapter-page__section">
          <h2>{section.title}</h2>
          <div className="chapter-page__prose prose">
            <ReactMarkdown>{section.body_md}</ReactMarkdown>
          </div>
        </section>
      ))}

      {exercises.length > 0 && (
        <section className="chapter-page__exercises" aria-label="Chapter exercises">
          <h2>Exercises</h2>
          <div className="chapter-page__chips">
            {exercises.map((exercise) => (
              <Link
                key={exercise.id}
                className="chapter-page__chip"
                to={`/exercise/${exercise.id}`}
              >
                {exercise.completed ? '✅ ' : ''}
                Exercise {exercise.id}: {exercise.title}
              </Link>
            ))}
          </div>
        </section>
      )}

      {exercises.length > 0 && (
        <p className="chapter-page__cta">
          <Link className="btn btn-primary" to={`/exercise/${exercises[0].id}`}>
            Start exercises
          </Link>
        </p>
      )}
    </article>
  )
}