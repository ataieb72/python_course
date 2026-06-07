import type { CourseResponse } from '../api/types'

export function findNextExercise(course: CourseResponse | undefined): {
  id: string
  title: string
  chapterId: number
} | null {
  if (!course) return null

  for (const part of course.parts) {
    if (part.coming_soon) continue
    for (const chapter of part.chapters) {
      if (chapter.coming_soon || chapter.exercises.length === 0) continue
      for (const exercise of chapter.exercises) {
        if (!exercise.completed) {
          return { id: exercise.id, title: exercise.title, chapterId: chapter.id }
        }
      }
    }
  }

  return null
}