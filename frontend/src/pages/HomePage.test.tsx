import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { HomePage } from './HomePage'

function renderHome() {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter>
        <HomePage />
      </MemoryRouter>
    </QueryClientProvider>,
  )
}

describe('HomePage', () => {
  it('shows_start_cta_when_no_progress', async () => {
    vi.spyOn(api, 'getProgress').mockResolvedValue({
      total_exercises: 14,
      completed: 0,
      in_progress: 0,
      remaining: 14,
      chapters: [],
    })
    vi.spyOn(api, 'getLastExercise').mockResolvedValue({
      exercise_id: null,
      title: null,
      chapter_id: null,
      visited_at: null,
    })

    renderHome()
    expect(await screen.findByRole('link', { name: 'Read Chapter 1' })).toHaveAttribute('href', '/chapter/1')
    expect(screen.getByRole('link', { name: 'Jump to exercises' })).toHaveAttribute('href', '/exercise/1-1')
  })

  it('shows_resume_when_last_exercise_exists', async () => {
    vi.spyOn(api, 'getProgress').mockResolvedValue({
      total_exercises: 14,
      completed: 2,
      in_progress: 0,
      remaining: 12,
      chapters: [],
    })
    vi.spyOn(api, 'getLastExercise').mockResolvedValue({
      exercise_id: '2-3',
      title: 'Personal Message',
      chapter_id: 2,
      visited_at: '2026-06-07T12:00:00Z',
    })

    renderHome()
    expect(await screen.findByRole('link', { name: 'Resume' })).toHaveAttribute('href', '/exercise/2-3')
    expect(screen.getByText(/Exercise 2-3: Personal Message/)).toBeInTheDocument()
  })
})