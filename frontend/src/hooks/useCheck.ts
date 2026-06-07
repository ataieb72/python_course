import { useQueryClient } from '@tanstack/react-query'
import { useCallback, useState } from 'react'
import { ApiError, checkCode } from '../api/client'
import type { CheckResult } from '../api/types'

export function useCheck() {
  const queryClient = useQueryClient()
  const [isChecking, setIsChecking] = useState(false)
  const [result, setResult] = useState<CheckResult | null>(null)

  const check = useCallback(
    async (exerciseId: string, code: string) => {
      setIsChecking(true)
      setResult(null)

      try {
        const response = await checkCode(exerciseId, code)
        setResult(response)

        if (response.passed) {
          await queryClient.invalidateQueries({ queryKey: ['course'] })
          await queryClient.invalidateQueries({ queryKey: ['exercise', exerciseId] })
          await queryClient.invalidateQueries({ queryKey: ['progress'] })
        }
      } catch (error) {
        const detail = error instanceof ApiError ? error.detail : 'Check failed'
        setResult({
          passed: false,
          stdout: '',
          stderr: '',
          exit_code: 1,
          duration_ms: 0,
          timed_out: false,
          feedback: detail,
          tests_run: 1,
          tests_passed: 0,
        })
      } finally {
        setIsChecking(false)
      }
    },
    [queryClient],
  )

  const reset = useCallback(() => {
    setResult(null)
  }, [])

  return { check, isChecking, result, reset }
}