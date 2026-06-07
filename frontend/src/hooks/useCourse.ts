import { useQuery } from '@tanstack/react-query'
import { getCourse } from '../api/client'

export function useCourse() {
  return useQuery({
    queryKey: ['course'],
    queryFn: getCourse,
  })
}