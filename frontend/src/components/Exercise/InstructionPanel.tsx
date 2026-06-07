import { Link } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import './InstructionPanel.css'

interface InstructionPanelProps {
  exerciseId: string
  chapterId: number
  title: string
  promptMd: string
}

export function InstructionPanel({ exerciseId, chapterId, title, promptMd }: InstructionPanelProps) {
  return (
    <section className="instruction-panel" aria-label="Exercise instructions">
      <header className="instruction-panel__header">
        <Link className="instruction-panel__chapter-link" to={`/chapter/${chapterId}`}>
          Read Chapter {chapterId}
        </Link>
        <h1>
          Exercise {exerciseId}: {title}
        </h1>
      </header>
      <div className="instruction-panel__body prose">
        <ReactMarkdown>{promptMd}</ReactMarkdown>
      </div>
    </section>
  )
}