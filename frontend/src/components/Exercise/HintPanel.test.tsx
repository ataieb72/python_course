import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import { HintPanel } from './HintPanel'

const HINTS = [
  'Level one nudge',
  'Level two approach',
  'Level three solution',
]

describe('HintPanel', () => {
  it('hidden_until_failed_check', () => {
    render(
      <HintPanel
        hints={HINTS}
        revealedLevel={0}
        open={false}
        onToggle={() => undefined}
        onRevealNext={() => undefined}
      />,
    )
    expect(screen.queryByRole('button', { name: /hint/i })).not.toBeInTheDocument()
  })

  it('shows_progressive_hints', async () => {
    const user = userEvent.setup()
    const onRevealNext = vi.fn()

    render(
      <HintPanel
        hints={HINTS}
        revealedLevel={1}
        open={true}
        onToggle={() => undefined}
        onRevealNext={onRevealNext}
      />,
    )

    expect(screen.getByText('Hint 1 of 3')).toBeInTheDocument()
    expect(screen.getByText('Level one nudge')).toBeInTheDocument()
    expect(screen.queryByText('Level two approach')).not.toBeInTheDocument()

    await user.click(screen.getByRole('button', { name: 'Reveal next hint (2/3)' }))
    expect(onRevealNext).toHaveBeenCalled()
  })

  it('shows_all_revealed_levels', () => {
    render(
      <HintPanel
        hints={HINTS}
        revealedLevel={3}
        open={true}
        onToggle={() => undefined}
        onRevealNext={() => undefined}
      />,
    )

    expect(screen.getByText('Level one nudge')).toBeInTheDocument()
    expect(screen.getByText('Level two approach')).toBeInTheDocument()
    expect(screen.getByText('Level three solution')).toBeInTheDocument()
    expect(screen.queryByRole('button', { name: /Reveal next hint/ })).not.toBeInTheDocument()
  })
})