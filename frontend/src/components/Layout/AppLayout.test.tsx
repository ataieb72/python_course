import { render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../../api/client'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { AppLayout } from './AppLayout'

vi.spyOn(api, 'getCourse').mockResolvedValue({
  parts: [{ id: 'part-1', title: 'Basics', coming_soon: false, chapters: [] }],
  stats: { total_exercises: 0, completed: 0 },
})

function renderLayout(path: string) {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return render(
    <QueryClientProvider client={client}>
      <MemoryRouter initialEntries={[path]}>
        <Routes>
          <Route path="/" element={<AppLayout />}>
            <Route index element={<div>Home content</div>} />
            <Route path="exercise/:id" element={<div>Exercise content</div>} />
          </Route>
        </Routes>
      </MemoryRouter>
    </QueryClientProvider>,
  )
}

describe('AppLayout', () => {
  it('renders_sidebar_and_main', async () => {
    renderLayout('/exercise/1-1')
    expect(await screen.findByLabelText('Course navigation')).toBeInTheDocument()
    expect(screen.getByText('Exercise content')).toBeInTheDocument()
  })
})