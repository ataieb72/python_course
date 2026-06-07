import './HintPanel.css'

interface HintPanelProps {
  hints: string[]
  revealedLevel: number
  open: boolean
  onToggle: () => void
  onRevealNext: () => void
}

export function HintPanel({ hints, revealedLevel, open, onToggle, onRevealNext }: HintPanelProps) {
  if (!hints.length || revealedLevel === 0) return null

  const visibleHints = hints.slice(0, revealedLevel)
  const hasMore = revealedLevel < hints.length
  const total = hints.length

  return (
    <section className="hint-panel" aria-label="Exercise hints">
      <div className="hint-panel__header">
        <button type="button" className="hint-panel__toggle" onClick={onToggle} aria-expanded={open}>
          {open ? 'Hide hints' : 'Show hints'}
        </button>
        <span className="hint-panel__level" aria-live="polite">
          Hint {revealedLevel} of {total}
        </span>
      </div>
      {open && (
        <div className="hint-panel__body">
          {visibleHints.map((hint, index) => (
            <div key={index} className="hint-panel__item">
              <p className="hint-panel__label">Level {index + 1}</p>
              <p className="hint-panel__text">{hint}</p>
            </div>
          ))}
          {hasMore && (
            <button type="button" className="hint-panel__next btn btn-secondary" onClick={onRevealNext}>
              Reveal next hint ({revealedLevel + 1}/{total})
            </button>
          )}
        </div>
      )}
    </section>
  )
}