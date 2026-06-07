import { act, renderHook } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import * as api from '../api/client'
import { useAutoSave } from './useAutoSave'

describe('useAutoSave', () => {
  beforeEach(() => {
    vi.useFakeTimers()
  })

  afterEach(() => {
    vi.useRealTimers()
    vi.restoreAllMocks()
  })

  it('debounces_put_requests', async () => {
    const saveSpy = vi.spyOn(api, 'saveExerciseCode').mockResolvedValue({ status: 'saved' })

    const { rerender } = renderHook(
      ({ code }) => useAutoSave('2-1', code),
      { initialProps: { code: 'a' } },
    )

    rerender({ code: 'ab' })
    rerender({ code: 'abc' })

    expect(saveSpy).not.toHaveBeenCalled()

    await act(async () => {
      await vi.advanceTimersByTimeAsync(500)
    })

    expect(saveSpy).toHaveBeenCalledTimes(1)
    expect(saveSpy).toHaveBeenCalledWith('2-1', 'abc')
  })

  it('retries_on_failure', async () => {
    const saveSpy = vi
      .spyOn(api, 'saveExerciseCode')
      .mockRejectedValueOnce(new Error('fail'))
      .mockRejectedValueOnce(new Error('fail'))
      .mockRejectedValueOnce(new Error('fail'))

    const { result } = renderHook(() => useAutoSave('2-1', 'code'))

    await act(async () => {
      await vi.advanceTimersByTimeAsync(500)
    })

    expect(saveSpy).toHaveBeenCalledTimes(3)
    expect(result.current.status).toBe('error')
  })
})