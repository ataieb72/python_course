import { afterEach, describe, expect, it, vi } from 'vitest'
import { ApiError, getCourse } from './client'

afterEach(() => {
  vi.restoreAllMocks()
})

describe('api client', () => {
  it('parses_course_response', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue({
        ok: true,
        json: async () => ({
          parts: [{ id: 'part-1', title: 'Basics', chapters: [], coming_soon: false }],
          stats: { total_exercises: 14, completed: 0 },
        }),
      }),
    )

    const course = await getCourse()
    expect(course.stats.total_exercises).toBe(14)
    expect(course.parts[0].id).toBe('part-1')
  })

  it('throws_on_404', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue({
        ok: false,
        status: 404,
        statusText: 'Not Found',
        json: async () => ({ detail: 'Exercise 99-99 not found' }),
      }),
    )

    await expect(getCourse()).rejects.toBeInstanceOf(ApiError)
    await expect(getCourse()).rejects.toMatchObject({
      status: 404,
      detail: 'Exercise 99-99 not found',
    })
  })
})