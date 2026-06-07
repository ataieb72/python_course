import { render, screen } from '@testing-library/react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { describe, expect, it, vi } from 'vitest'
import * as api from './api/client'
import App from './App'

vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom')
  return {
    ...actual,
    RouterProvider: () => <div>Router mounted</div>,
  }
})

describe('App', () => {
  it('renders_app_shell', () => {
    vi.spyOn(api, 'getProgress').mockResolvedValue({
      total_exercises: 0,
      completed: 0,
      in_progress: 0,
      remaining: 0,
      chapters: [],
    })

    const client = new QueryClient()
    render(
      <QueryClientProvider client={client}>
        <App />
      </QueryClientProvider>,
    )
    expect(screen.getByText('Router mounted')).toBeInTheDocument()
  })
})