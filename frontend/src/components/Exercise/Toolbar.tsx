import './Toolbar.css'

interface ToolbarProps {
  onRun: () => void
  onCheck: () => void
  onReset: () => void
  onHint: () => void
  onPrev?: () => void
  onNext?: () => void
  runLoading?: boolean
  checkLoading?: boolean
  checkDisabled?: boolean
  hintDisabled?: boolean
  buttonsDisabled?: boolean
  hasPrev?: boolean
  hasNext?: boolean
}

export function Toolbar({
  onRun,
  onCheck,
  onReset,
  onHint,
  onPrev,
  onNext,
  runLoading = false,
  checkLoading = false,
  checkDisabled = false,
  hintDisabled = true,
  buttonsDisabled = false,
  hasPrev = false,
  hasNext = false,
}: ToolbarProps) {
  const disabled = buttonsDisabled || runLoading || checkLoading

  return (
    <div className="exercise-toolbar">
      <div className="exercise-toolbar__nav">
        <button
          type="button"
          className="btn btn-secondary btn-icon"
          onClick={onPrev}
          disabled={!hasPrev || disabled}
          aria-label="Previous exercise"
        >
          ←
        </button>
        <button
          type="button"
          className="btn btn-secondary btn-icon"
          onClick={onNext}
          disabled={!hasNext || disabled}
          aria-label="Next exercise"
        >
          →
        </button>
      </div>
      <div className="exercise-toolbar__actions">
        <button
          type="button"
          className="btn btn-primary"
          onClick={onCheck}
          disabled={checkDisabled || disabled}
          title={checkDisabled ? 'Check Answer is not available for this exercise' : undefined}
        >
          {checkLoading ? 'Checking…' : 'Check Answer'}
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={onRun}
          disabled={disabled}
        >
          {runLoading ? 'Running…' : 'Run'}
        </button>
        <button type="button" className="btn btn-secondary" onClick={onHint} disabled={hintDisabled || disabled}>
          Hint
        </button>
        <button type="button" className="btn btn-secondary" onClick={onReset} disabled={disabled}>
          Reset
        </button>
      </div>
    </div>
  )
}