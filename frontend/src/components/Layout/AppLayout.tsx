import { useState } from 'react'
import { Outlet, useLocation } from 'react-router-dom'
import { Sidebar } from '../Sidebar/Sidebar'
import './AppLayout.css'

export function AppLayout() {
  const location = useLocation()
  const isHome = location.pathname === '/'
  const [drawerOpen, setDrawerOpen] = useState(false)

  if (isHome) {
    return (
      <div className="app-layout">
        <main className="app-main full-width">
          <Outlet />
        </main>
      </div>
    )
  }

  return (
    <div className="app-layout">
      <button
        type="button"
        className="mobile-menu-btn"
        onClick={() => setDrawerOpen(true)}
        aria-label="Open course menu"
      >
        ☰ Menu
      </button>
      <div
        className={`sidebar-overlay ${drawerOpen ? 'visible' : ''}`}
        onClick={() => setDrawerOpen(false)}
        aria-hidden={!drawerOpen}
      />
      <div className={`sidebar-drawer ${drawerOpen ? 'open' : ''}`}>
        <Sidebar onNavigate={() => setDrawerOpen(false)} />
      </div>
      <main className="app-main">
        <Outlet />
      </main>
    </div>
  )
}