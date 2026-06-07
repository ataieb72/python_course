import './OutputPanel.css'

export interface OutputPanelProps {
  stdout?: string
  stderr?: string
  durationMs?: number
  isRunning?: boolean
}

export function OutputPanel({
  stdout = '',
  stderr = '',
  durationMs,
  isRunning = false,
}: OutputPanelProps) {
  const hasOutput = Boolean(stdout || stderr)

  return (
    <section className="output-panel" aria-label="Program output" aria-live="polite">
      <div className="output-panel__header">
        Output
        {durationMs !== undefined && !isRunning && (
          <span className="output-panel__duration">{durationMs} ms</span>
        )}
      </div>
      <pre className="output-panel__body">
        {isRunning ? (
          'Running…'
        ) : hasOutput ? (
          <>
            {stdout}
            {stderr ? <span className="output-panel__stderr">{stderr}</span> : null}
          </>
        ) : (
          'Click Run to see output.'
        )}
      </pre>
    </section>
  )
}