import { createBrowserRouter, Navigate } from 'react-router-dom'
import { AppLayout } from './components/Layout/AppLayout'
import { ChapterPage } from './pages/ChapterPage'
import { CoursePage } from './pages/CoursePage'
import { ExercisePage } from './pages/ExercisePage'
import { HomePage } from './pages/HomePage'
import { NotFoundPage } from './pages/NotFoundPage'
import { ProgressPage } from './pages/ProgressPage'

export const router = createBrowserRouter([
  {
    path: '/',
    element: <AppLayout />,
    children: [
      { index: true, element: <HomePage /> },
      { path: 'course', element: <CoursePage /> },
      { path: 'chapter/:id', element: <ChapterPage /> },
      { path: 'exercise/:id', element: <ExercisePage /> },
      { path: 'progress', element: <ProgressPage /> },
      { path: '404', element: <NotFoundPage /> },
      { path: '*', element: <Navigate to="/404" replace /> },
    ],
  },
])