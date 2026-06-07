import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'
import { ResultBanner } from './ResultBanner'

describe('ResultBanner', () => {
  it('shows_success_on_pass', () => {
    render(
      <ResultBanner
        result={{
          passed: true,
          stdout: 'ok\n',
          stderr: '',
          exit_code: 0,
          duration_ms: 10,
          timed_out: false,
          feedback: 'Correct!',
          tests_run: 1,
          tests_passed: 1,
        }}
      />,
    )

    expect(screen.getByText(/Correct! Great work/)).toBeInTheDocument()
  })

  it('shows_feedback_on_fail', () => {
    render(
      <ResultBanner
        result={{
          passed: false,
          stdout: 'Hi\n',
          stderr: '',
          exit_code: 0,
          duration_ms: 10,
          timed_out: false,
          feedback: "Expected output to contain 'Hello'",
          expected: 'Hello\n',
          actual: 'Hi\n',
          tests_run: 1,
          tests_passed: 0,
          hint: 'Check your string.',
        }}
      />,
    )

    expect(screen.getByText(/Expected output to contain/)).toBeInTheDocument()
    expect(screen.getByText('Hello')).toBeInTheDocument()
    expect(screen.getByText('Hi')).toBeInTheDocument()
    expect(screen.getByText(/Check your string/)).toBeInTheDocument()
  })
})