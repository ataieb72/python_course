import { useState } from 'react'
import { useCourse } from '../../hooks/useCourse'
import { CourseTree } from './CourseTree'
import './Sidebar.css'

interface SidebarProps {
  onNavigate?: () => void
}

export function Sidebar({ onNavigate }: SidebarProps) {
  const { data, isLoading, error } = useCourse()
  const [collapsed, setCollapsed] = useState(false)

  return (
    <aside className={`sidebar ${collapsed ? 'collapsed' : ''}`} aria-label="Course navigation">
      <div className="sidebar-header">
        {collapsed ? '🐍' : 'Python Crash Course'}
      </div>
      <div className="sidebar-body">
        {isLoading && <p style={{ padding: '1rem', fontSize: '0.875rem' }}>Loading…</p>}
        {error && <p style={{ padding: '1rem', fontSize: '0.875rem', color: 'var(--color-error)' }}>Could not load course</p>}
        {data && <CourseTree course={data} collapsed={collapsed} onNavigate={onNavigate} />}
      </div>
      <div className="sidebar-footer">
        <button
          type="button"
          className="sidebar-toggle"
          onClick={() => setCollapsed((value) => !value)}
          aria-label={collapsed ? 'Expand sidebar' : 'Collapse sidebar'}
        >
          {collapsed ? '»' : '« Collapse'}
        </button>
      </div>
    </aside>
  )
}