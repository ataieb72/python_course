import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { ExercisePage } from './ExercisePage'

vi.mock('@monaco-editor/react', () => ({
  default: ({ value }: { value: string }) => <textarea data-testid="editor" value={value} readOnly />,
}))

function renderExercise(exerciseId = '2-1') {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter initialEntries={[`/exercise/${exerciseId}`]}>
        <Routes>
          <Route path="/exercise/:id" element={<ExercisePage />} />
        </Routes>
      </MemoryRouter>
    </QueryClientProvider>,
  )
}

const exercise = {
  id: '2-1',
  chapter_id: 2,
  chapter_title: 'Variables and Simple Data Types',
  title: 'Simple Message',
  prompt_md: '## Exercise 2-1\n\nWrite a message.',
  starter_code: '# start\n',
  saved_code: 'message = "Hi"\n',
  requires_input: false,
  completed: false,
  hints: [],
  last_run_at: null,
}

describe('ExercisePage', () => {
  it('shows_loading_skeleton', () => {
    vi.spyOn(api, 'getExercise').mockReturnValue(new Promise(() => undefined))
    vi.spyOn(api, 'getExerciseNavigation').mockReturnValue(new Promise(() => undefined))

    renderExercise()
    expect(document.querySelector('.exercise-skeleton')).toBeInTheDocument()
  })

  it('renders_exercise_title', async () => {
    vi.spyOn(api, 'getExercise').mockResolvedValue(exercise)
    vi.spyOn(api, 'getExerciseNavigation').mockResolvedValue({
      previous_id: null,
      next_id: '2-2',
      chapter_id: 2,
    })
    vi.spyOn(api, 'saveExerciseCode').mockResolvedValue({ status: 'saved' })

    renderExercise()

    expect(await screen.findByRole('heading', { name: /Exercise 2-1: Simple Message/ })).toBeInTheDocument()
    expect(screen.getByTestId('editor')).toHaveValue('message = "Hi"\n')
    expect(screen.getByRole('button', { name: 'Previous exercise' })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'Next exercise' })).toBeEnabled()
  })
})