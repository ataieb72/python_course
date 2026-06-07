import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { ChapterPage } from './ChapterPage'

vi.mock('../hooks/useCourse', () => ({
  useCourse: () => ({
    data: {
      parts: [
        {
          id: 'part-1',
          title: 'Basics',
          coming_soon: false,
          chapters: [
            {
              id: 2,
              title: 'Variables and Simple Data Types',
              completion_percent: 0,
              coming_soon: false,
              exercises: [
                { id: '2-1', title: 'Simple Message', completed: false },
                { id: '2-2', title: 'Simple Messages', completed: true },
              ],
            },
          ],
        },
      ],
      stats: { total_exercises: 2, completed: 1 },
    },
    isLoading: false,
    error: null,
  }),
}))

function renderChapter(chapterId = '2') {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter initialEntries={[`/chapter/${chapterId}`]}>
        <Routes>
          <Route path="/chapter/:id" element={<ChapterPage />} />
        </Routes>
      </MemoryRouter>
    </QueryClientProvider>,
  )
}

describe('ChapterPage', () => {
  it('renders_sections', async () => {
    vi.spyOn(api, 'getChapter').mockResolvedValue({
      id: 2,
      title: 'Variables and Simple Data Types',
      sections: [
        {
          id: 'variables',
          title: 'Variables',
          type: 'reading',
          body_md: 'A **variable** holds a value.',
        },
      ],
    })

    renderChapter()

    expect(
      await screen.findByRole('heading', { name: /Chapter 2: Variables and Simple Data Types/ }),
    ).toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'Variables' })).toBeInTheDocument()
    expect(screen.getByText('variable')).toBeInTheDocument()
  })

  it('links_to_exercises', async () => {
    vi.spyOn(api, 'getChapter').mockResolvedValue({
      id: 2,
      title: 'Variables and Simple Data Types',
      sections: [{ id: 'variables', title: 'Variables', type: 'reading', body_md: 'Text' }],
    })

    renderChapter()

    await screen.findByRole('heading', { name: /Chapter 2/ })

    const firstExercise = screen.getByRole('link', { name: /Exercise 2-1: Simple Message/ })
    expect(firstExercise).toHaveAttribute('href', '/exercise/2-1')
    expect(screen.getByRole('link', { name: /✅ Exercise 2-2/ })).toHaveAttribute(
      'href',
      '/exercise/2-2',
    )
    expect(screen.getByRole('link', { name: 'Start exercises' })).toHaveAttribute(
      'href',
      '/exercise/2-1',
    )
  })
})