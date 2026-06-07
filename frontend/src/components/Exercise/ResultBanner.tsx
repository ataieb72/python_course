import type { CheckResult } from '../../api/types'
import './ResultBanner.css'

interface ResultBannerProps {
  result: CheckResult | null
}

export function ResultBanner({ result }: ResultBannerProps) {
  if (!result) return null

  const className = result.passed ? 'result-banner result-banner--pass' : 'result-banner result-banner--fail'

  return (
    <div className={className} role="status" aria-live="polite">
      <p className="result-banner__message">
        {result.passed ? '✅ Correct! Great work.' : result.feedback}
      </p>
      {!result.passed && result.expected && result.actual && (
        <div className="result-banner__diff">
          <div>
            <span className="result-banner__label">Expected</span>
            <pre>{result.expected}</pre>
          </div>
          <div>
            <span className="result-banner__label">Your output</span>
            <pre>{result.actual}</pre>
          </div>
        </div>
      )}
      {!result.passed && result.hint && (
        <p className="result-banner__hint">
          <strong>Hint:</strong> {result.hint}
        </p>
      )}
    </div>
  )
}