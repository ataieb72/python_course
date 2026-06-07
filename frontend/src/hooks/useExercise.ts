import { useQuery } from '@tanstack/react-query'
import { getExercise, getExerciseNavigation } from '../api/client'

export function useExercise(exerciseId: string | undefined) {
  return useQuery({
    queryKey: ['exercise', exerciseId],
    queryFn: () => getExercise(exerciseId!),
    enabled: Boolean(exerciseId),
  })
}

export function useExerciseNavigation(exerciseId: string | undefined) {
  return useQuery({
    queryKey: ['exercise', exerciseId, 'navigation'],
    queryFn: () => getExerciseNavigation(exerciseId!),
    enabled: Boolean(exerciseId),
  })
}