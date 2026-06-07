import { Link } from 'react-router-dom'
import { useCourse } from '../hooks/useCourse'

export function CoursePage() {
  const { data, isLoading } = useCourse()

  if (isLoading) return <div style={{ padding: '2rem' }}>Loading course…</div>

  return (
    <div style={{ padding: '2rem', maxWidth: 720 }}>
      <h1>Course Overview</h1>
      {data?.parts.map((part, index) => (
        <section key={part.id} style={{ marginBottom: '2rem' }}>
          <h2>
            Part {index + 1}: {part.title}
            {part.coming_soon && <span style={{ marginLeft: 8, fontSize: '0.875rem', color: '#64748b' }}>(Coming soon)</span>}
          </h2>
          <ul>
            {part.chapters.map((chapter) => (
              <li key={chapter.id}>
                <Link to={`/chapter/${chapter.id}`}>
                  Chapter {chapter.id}: {chapter.title}
                </Link>
                {' '}
                <span style={{ color: '#64748b', fontSize: '0.875rem' }}>
                  ({chapter.completion_percent}%)
                </span>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  )
}