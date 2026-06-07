import { act, renderHook, waitFor } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { useExecute } from './useExecute'

describe('useExecute', () => {
  it('calls_run_endpoint', async () => {
    const runSpy = vi.spyOn(api, 'runCode').mockResolvedValue({
      stdout: 'hi\n',
      stderr: '',
      exit_code: 0,
      duration_ms: 25,
      timed_out: false,
    })

    const { result } = renderHook(() => useExecute())

    await act(async () => {
      await result.current.execute('2-1', 'print("hi")')
    })

    expect(runSpy).toHaveBeenCalledWith('2-1', 'print("hi")')
    expect(result.current.result?.stdout).toBe('hi\n')
  })

  it('sets_loading_state', async () => {
    let resolveRun: (value: Awaited<ReturnType<typeof api.runCode>>) => void = () => undefined
    vi.spyOn(api, 'runCode').mockImplementation(
      () =>
        new Promise((resolve) => {
          resolveRun = resolve
        }),
    )

    const { result } = renderHook(() => useExecute())

    act(() => {
      void result.current.execute('2-1', 'x')
    })

    await waitFor(() => {
      expect(result.current.isRunning).toBe(true)
    })

    await act(async () => {
      resolveRun({
        stdout: '',
        stderr: '',
        exit_code: 0,
        duration_ms: 1,
        timed_out: false,
      })
    })

    await waitFor(() => {
      expect(result.current.isRunning).toBe(false)
    })
  })
})