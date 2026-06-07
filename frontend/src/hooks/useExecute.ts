import { useCallback, useState } from 'react'
import { ApiError, runCode } from '../api/client'
import type { RunResult } from '../api/types'

export function useExecute() {
  const [isRunning, setIsRunning] = useState(false)
  const [result, setResult] = useState<RunResult | null>(null)

  const execute = useCallback(async (exerciseId: string, code: string) => {
    setIsRunning(true)
    setResult(null)

    try {
      const response = await runCode(exerciseId, code)
      setResult(response)
    } catch (error) {
      if (error instanceof ApiError && error.status === 408) {
        setResult({
          stdout: '',
          stderr: error.detail,
          exit_code: -1,
          duration_ms: 5000,
          timed_out: true,
        })
      } else {
        const detail = error instanceof Error ? error.message : 'Run failed'
        setResult({
          stdout: '',
          stderr: detail,
          exit_code: 1,
          duration_ms: 0,
          timed_out: false,
        })
      }
    } finally {
      setIsRunning(false)
    }
  }, [])

  const reset = useCallback(() => {
    setResult(null)
  }, [])

  return { execute, isRunning, result, reset }
}