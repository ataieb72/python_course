import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { ProgressPage } from './ProgressPage'

const course = {
  parts: [
    {
      id: 'part-1',
      title: 'Basics',
      coming_soon: false,
      chapters: [
        {
          id: 1,
          title: 'Getting Started',
          completion_percent: 33,
          coming_soon: false,
          exercises: [
            { id: '1-1', title: 'python.org', completed: true },
            { id: '1-2', title: 'Hello World Typos', completed: false },
            { id: '1-3', title: 'Infinite Skills', completed: false },
          ],
        },
        {
          id: 2,
          title: 'Variables and Simple Data Types',
          completion_percent: 0,
          coming_soon: false,
          exercises: [
            { id: '2-1', title: 'Simple Message', completed: false },
          ],
        },
      ],
    },
  ],
  stats: { total_exercises: 4, completed: 1 },
}

vi.mock('../hooks/useCourse', () => ({
  useCourse: () => ({ data: course, isLoading: false, error: null }),
}))

function renderProgressPage() {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter>
        <ProgressPage />
      </MemoryRouter>
    </QueryClientProvider>,
  )
}

describe('ProgressPage', () => {
  it('shows_chapter_completion', async () => {
    vi.spyOn(api, 'getProgress').mockResolvedValue({
      total_exercises: 4,
      completed: 1,
      in_progress: 0,
      remaining: 3,
      chapters: [
        {
          chapter_id: 1,
          title: 'Getting Started',
          total: 3,
          completed: 1,
          completion_percent: 33,
        },
        {
          chapter_id: 2,
          title: 'Variables and Simple Data Types',
          total: 1,
          completed: 0,
          completion_percent: 0,
        },
      ],
    })

    renderProgressPage()

    expect(await screen.findByText('1')).toBeInTheDocument()
    expect(screen.getByText('Completed')).toBeInTheDocument()
    expect(screen.getByText('3')).toBeInTheDocument()
    expect(screen.getByText('Remaining')).toBeInTheDocument()
    expect(screen.getByText(/Chapter 1: Getting Started/)).toBeInTheDocument()
    expect(screen.getByText(/1 \/ 3 exercises · 33%/)).toBeInTheDocument()
  })

  it('suggests_next_exercise', async () => {
    vi.spyOn(api, 'getProgress').mockResolvedValue({
      total_exercises: 4,
      completed: 1,
      in_progress: 0,
      remaining: 3,
      chapters: [],
    })

    renderProgressPage()

    expect(await screen.findByRole('heading', { name: 'Next up' })).toBeInTheDocument()
    expect(screen.getByText(/Exercise 1-2: Hello World Typos/)).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Continue' })).toHaveAttribute('href', '/exercise/1-2')
  })
})