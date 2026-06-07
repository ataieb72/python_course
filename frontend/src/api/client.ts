import type {
  ChapterResponse,
  CheckResult,
  CourseResponse,
  ExerciseDetailResponse,
  ExerciseNavigationResponse,
  LastExerciseResponse,
  ProgressResponse,
  RunResult,
} from './types'

const API_BASE = '/api/v1'

export class ApiError extends Error {
  status: number
  detail: string

  constructor(status: number, detail: string) {
    super(detail)
    this.name = 'ApiError'
    this.status = status
    this.detail = detail
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...init?.headers },
    ...init,
  })

  if (!response.ok) {
    let detail = response.statusText
    try {
      const body = (await response.json()) as { detail?: string }
      if (body.detail) detail = body.detail
    } catch {
      // ignore parse errors
    }
    throw new ApiError(response.status, detail)
  }

  return response.json() as Promise<T>
}

export function getCourse(): Promise<CourseResponse> {
  return request<CourseResponse>('/course')
}

export function getChapter(chapterId: number): Promise<ChapterResponse> {
  return request<ChapterResponse>(`/chapters/${chapterId}`)
}

export function getExercise(exerciseId: string): Promise<ExerciseDetailResponse> {
  return request<ExerciseDetailResponse>(`/exercises/${exerciseId}`)
}

export function getProgress(): Promise<ProgressResponse> {
  return request<ProgressResponse>('/progress')
}

export function getLastExercise(): Promise<LastExerciseResponse> {
  return request<LastExerciseResponse>('/progress/last')
}

export function getExerciseNavigation(
  exerciseId: string,
): Promise<ExerciseNavigationResponse> {
  return request<ExerciseNavigationResponse>(`/exercises/${exerciseId}/navigation`)
}

export function saveExerciseCode(
  exerciseId: string,
  code: string,
): Promise<{ status: string }> {
  return request<{ status: string }>(`/exercises/${exerciseId}/code`, {
    method: 'PUT',
    body: JSON.stringify({ code }),
  })
}

export function runCode(
  exerciseId: string,
  code: string,
  stdin = '',
): Promise<RunResult> {
  return request<RunResult>('/execute/run', {
    method: 'POST',
    body: JSON.stringify({ exercise_id: exerciseId, code, stdin }),
  })
}

export function checkCode(exerciseId: string, code: string): Promise<CheckResult> {
  return request<CheckResult>('/execute/check', {
    method: 'POST',
    body: JSON.stringify({ exercise_id: exerciseId, code }),
  })
}