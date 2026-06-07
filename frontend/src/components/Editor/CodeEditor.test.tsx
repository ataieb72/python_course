import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import { CodeEditor } from './CodeEditor'

vi.mock('@monaco-editor/react', () => ({
  default: ({
    value,
    onChange,
  }: {
    value: string
    onChange: (value: string | undefined) => void
  }) => (
    <textarea
      data-testid="monaco-fallback"
      value={value}
      onChange={(event) => onChange(event.target.value)}
    />
  ),
}))

describe('CodeEditor', () => {
  it('calls_onChange_when_text_changes', async () => {
    const user = userEvent.setup()
    const handleChange = vi.fn()

    render(<CodeEditor value="print(1)" onChange={handleChange} />)

    const editor = screen.getByTestId('monaco-fallback')
    await user.clear(editor)
    await user.type(editor, 'x')

    expect(handleChange).toHaveBeenCalled()
  })
})