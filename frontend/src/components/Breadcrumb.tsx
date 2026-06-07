import { Link } from 'react-router-dom'
import './Breadcrumb.css'

interface BreadcrumbProps {
  chapterId: number
  exerciseId: string
  exerciseTitle: string
}

export function Breadcrumb({ chapterId, exerciseId, exerciseTitle }: BreadcrumbProps) {
  return (
    <nav className="breadcrumb" aria-label="Breadcrumb">
      <Link to="/">Home</Link>
      <span className="sep">›</span>
      <span>Part I</span>
      <span className="sep">›</span>
      <Link to={`/chapter/${chapterId}`}>Ch {chapterId}</Link>
      <span className="sep">›</span>
      <span className="current">
        Exercise {exerciseId}: {exerciseTitle}
      </span>
    </nav>
  )
}