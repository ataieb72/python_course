import { render, screen } from '@testing-library/react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { createMemoryRouter, RouterProvider } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from './api/client'
import { AppLayout } from './components/Layout/AppLayout'
import { ExercisePage } from './pages/ExercisePage'

vi.mock('@monaco-editor/react', () => ({
  default: ({ value }: { value: string }) => (
    <textarea data-testid="monaco-fallback" value={value} readOnly />
  ),
}))

function renderExerciseRoute(exerciseId: string) {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  const router = createMemoryRouter(
    [
      {
        path: '/',
        element: <AppLayout />,
        children: [{ path: 'exercise/:id', element: <ExercisePage /> }],
      },
    ],
    { initialEntries: [`/exercise/${exerciseId}`] },
  )

  return render(
    <QueryClientProvider client={client}>
      <RouterProvider router={router} />
    </QueryClientProvider>,
  )
}

describe('router', () => {
  it('navigates_to_exercise_page', async () => {
    vi.spyOn(api, 'getCourse').mockResolvedValue({
      parts: [{ id: 'part-1', title: 'Basics', coming_soon: false, chapters: [] }],
      stats: { total_exercises: 14, completed: 0 },
    })
    vi.spyOn(api, 'getExerciseNavigation').mockResolvedValue({
      previous_id: null,
      next_id: '2-2',
      chapter_id: 2,
    })
    vi.spyOn(api, 'saveExerciseCode').mockResolvedValue({ status: 'saved' })
    vi.spyOn(api, 'getExercise').mockResolvedValue({
      id: '2-1',
      chapter_id: 2,
      chapter_title: 'Variables and Simple Data Types',
      title: 'Simple Message',
      prompt_md: 'Test prompt',
      starter_code: '',
      saved_code: '',
      requires_input: false,
      completed: false,
      last_run_at: null,
      hints: [],
    })

    renderExerciseRoute('2-1')
    expect(
      await screen.findByRole('heading', { level: 1, name: /Exercise 2-1: Simple Message/ }),
    ).toBeInTheDocument()
  })
})