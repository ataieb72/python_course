import { useCallback, useEffect, useRef, useState } from 'react'
import { saveExerciseCode } from '../api/client'

export type SaveStatus = 'idle' | 'saving' | 'saved' | 'error'

const DEBOUNCE_MS = 500
const MAX_RETRIES = 3

export function useAutoSave(exerciseId: string | undefined, code: string) {
  const [status, setStatus] = useState<SaveStatus>('idle')
  const timeoutRef = useRef<ReturnType<typeof setTimeout> | null>(null)
  const lastSavedRef = useRef<string>('')
  const codeRef = useRef(code)

  codeRef.current = code

  const persist = useCallback(async (value: string, attempt = 0): Promise<void> => {
    if (!exerciseId || value === lastSavedRef.current) return

    setStatus('saving')
    try {
      await saveExerciseCode(exerciseId, value)
      lastSavedRef.current = value
      setStatus('saved')
    } catch {
      if (attempt < MAX_RETRIES - 1) {
        await persist(value, attempt + 1)
      } else {
        setStatus('error')
      }
    }
  }, [exerciseId])

  const flush = useCallback(async () => {
    if (timeoutRef.current) {
      clearTimeout(timeoutRef.current)
      timeoutRef.current = null
    }
    await persist(codeRef.current)
  }, [persist])

  useEffect(() => {
    if (!exerciseId) return

    if (timeoutRef.current) clearTimeout(timeoutRef.current)

    timeoutRef.current = setTimeout(() => {
      void persist(code)
    }, DEBOUNCE_MS)

    return () => {
      if (timeoutRef.current) clearTimeout(timeoutRef.current)
    }
  }, [exerciseId, code, persist])

  useEffect(() => {
    lastSavedRef.current = ''
    setStatus('idle')
  }, [exerciseId])

  return { status, flush }
}