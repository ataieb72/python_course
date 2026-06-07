export interface ExerciseSummary {
  id: string
  title: string
  completed: boolean
}

export interface ChapterSummary {
  id: number
  title: string
  exercises: ExerciseSummary[]
  completion_percent: number
  coming_soon: boolean
}

export interface PartSummary {
  id: string
  title: string
  chapters: ChapterSummary[]
  coming_soon: boolean
}

export interface CourseStats {
  total_exercises: number
  completed: number
}

export interface CourseResponse {
  parts: PartSummary[]
  stats: CourseStats
}

export interface Section {
  id: string
  title: string
  type: string
  body_md: string
}

export interface ChapterResponse {
  id: number
  title: string
  sections: Section[]
}

export interface ExerciseDetailResponse {
  id: string
  chapter_id: number
  chapter_title: string
  title: string
  prompt_md: string
  starter_code: string
  saved_code: string
  requires_input: boolean
  completed: boolean
  hints: string[]
  last_run_at: string | null
}

export interface ChapterProgress {
  chapter_id: number
  title: string
  total: number
  completed: number
  completion_percent: number
}

export interface ProgressResponse {
  total_exercises: number
  completed: number
  in_progress: number
  remaining: number
  chapters: ChapterProgress[]
}

export interface LastExerciseResponse {
  exercise_id: string | null
  title: string | null
  chapter_id: number | null
  visited_at: string | null
}

export interface ExerciseNavigationResponse {
  previous_id: string | null
  next_id: string | null
  chapter_id: number
}

export interface RunResult {
  stdout: string
  stderr: string
  exit_code: number
  duration_ms: number
  timed_out: boolean
}

export interface CheckResult {
  passed: boolean
  stdout: string
  stderr: string
  exit_code: number
  duration_ms: number
  timed_out: boolean
  feedback: string
  tests_run: number
  tests_passed: number
  expected?: string | null
  actual?: string | null
  hint?: string | null
}