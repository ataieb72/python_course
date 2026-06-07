import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it } from 'vitest'
import { InstructionPanel } from './InstructionPanel'

describe('InstructionPanel', () => {
  it('renders_markdown_headings', () => {
    render(
      <MemoryRouter>
        <InstructionPanel
          exerciseId="2-1"
          chapterId={2}
          title="Simple Message"
          promptMd={`## Exercise 2-1

Store a message in a variable.`}
        />
      </MemoryRouter>,
    )

    expect(screen.getByRole('heading', { level: 1, name: /Exercise 2-1: Simple Message/ })).toBeInTheDocument()
    expect(screen.getByRole('heading', { level: 2, name: 'Exercise 2-1' })).toBeInTheDocument()
  })

  it('links_to_chapter', () => {
    render(
      <MemoryRouter>
        <InstructionPanel
          exerciseId="2-1"
          chapterId={2}
          title="Simple Message"
          promptMd="## Exercise 2-1"
        />
      </MemoryRouter>,
    )

    expect(screen.getByRole('link', { name: 'Read Chapter 2' })).toHaveAttribute('href', '/chapter/2')
  })
})