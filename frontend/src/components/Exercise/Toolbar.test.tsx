import { render, screen } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import { Toolbar } from './Toolbar'

describe('Toolbar', () => {
  it('disables_buttons_when_loading', () => {
    render(
      <Toolbar
        onRun={vi.fn()}
        onCheck={vi.fn()}
        onReset={vi.fn()}
        onHint={vi.fn()}
        runLoading
        buttonsDisabled
      />,
    )

    expect(screen.getByRole('button', { name: 'Running…' })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'Check Answer' })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'Reset' })).toBeDisabled()
  })
})