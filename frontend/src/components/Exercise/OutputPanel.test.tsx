import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'
import { OutputPanel } from './OutputPanel'

describe('OutputPanel', () => {
  it('renders_stdout', () => {
    render(<OutputPanel stdout="Hello, World!\n" durationMs={42} />)

    expect(screen.getByText(/Hello, World!/)).toBeInTheDocument()
    expect(screen.getByText('42 ms')).toBeInTheDocument()
  })

  it('renders_stderr_in_red', () => {
    render(<OutputPanel stderr="NameError: x is not defined" />)

    const stderr = screen.getByText('NameError: x is not defined')
    expect(stderr).toHaveClass('output-panel__stderr')
  })
})