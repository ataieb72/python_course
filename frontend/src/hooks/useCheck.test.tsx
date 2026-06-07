import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { act, renderHook, waitFor } from '@testing-library/react'
import type { ReactNode } from 'react'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { useCheck } from './useCheck'

function wrapper(client: QueryClient) {
  return function Wrapper({ children }: { children: ReactNode }) {
    return <QueryClientProvider client={client}>{children}</QueryClientProvider>
  }
}

describe('useCheck', () => {
  it('calls_check_endpoint', async () => {
    const checkSpy = vi.spyOn(api, 'checkCode').mockResolvedValue({
      passed: true,
      stdout: 'Hello Python world!\n',
      stderr: '',
      exit_code: 0,
      duration_ms: 30,
      timed_out: false,
      feedback: 'Correct!',
      tests_run: 1,
      tests_passed: 1,
    })

    const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
    const { result } = renderHook(() => useCheck(), { wrapper: wrapper(client) })

    await act(async () => {
      await result.current.check('1-2', 'print("Hello Python world!")')
    })

    expect(checkSpy).toHaveBeenCalledWith('1-2', 'print("Hello Python world!")')
    expect(result.current.result?.passed).toBe(true)
  })

  it('invalidates_course_query_on_pass', async () => {
    vi.spyOn(api, 'checkCode').mockResolvedValue({
      passed: true,
      stdout: '',
      stderr: '',
      exit_code: 0,
      duration_ms: 1,
      timed_out: false,
      feedback: 'Correct!',
      tests_run: 1,
      tests_passed: 1,
    })

    const client = new QueryClient({ defaultOptions: { queries: { retry: false } } })
    const invalidateSpy = vi.spyOn(client, 'invalidateQueries')

    const { result } = renderHook(() => useCheck(), { wrapper: wrapper(client) })

    await act(async () => {
      await result.current.check('1-2', 'x')
    })

    await waitFor(() => {
      expect(invalidateSpy).toHaveBeenCalledWith({ queryKey: ['course'] })
    })
  })
})