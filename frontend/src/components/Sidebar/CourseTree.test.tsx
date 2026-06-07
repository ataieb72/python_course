import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it } from 'vitest'
import type { CourseResponse } from '../../api/types'
import { CourseTree } from './CourseTree'

const mockCourse: CourseResponse = {
  parts: [
    {
      id: 'part-1',
      title: 'Basics',
      coming_soon: false,
      chapters: [
        {
          id: 1,
          title: 'Getting Started',
          completion_percent: 0,
          coming_soon: false,
          exercises: [
            { id: '1-1', title: 'python.org', completed: false },
            { id: '1-2', title: 'Hello World Typos', completed: true },
          ],
        },
      ],
    },
  ],
  stats: { total_exercises: 2, completed: 1 },
}

function renderTree(initialPath = '/') {
  return render(
    <MemoryRouter initialEntries={[initialPath]}>
      <CourseTree course={mockCourse} collapsed={false} />
    </MemoryRouter>,
  )
}

describe('CourseTree', () => {
  it('renders_chapters', () => {
    renderTree()
    expect(screen.getByText(/Ch 1: Getting Started/)).toBeInTheDocument()
    expect(screen.getByText(/Exercise 1-1: python.org/)).toBeInTheDocument()
  })

  it('shows_checkmark_for_completed', () => {
    renderTree()
    expect(screen.getByText(/✅ Exercise 1-2/)).toBeInTheDocument()
  })

  it('shows_read_chapter_link', () => {
    renderTree()
    const link = screen.getByRole('link', { name: '📖 Read chapter' })
    expect(link).toHaveAttribute('href', '/chapter/1')
  })

  it('highlights_active_chapter', () => {
    renderTree('/chapter/1')
    const link = screen.getByRole('link', { name: '📖 Read chapter' })
    expect(link.className).toContain('active')
  })
})