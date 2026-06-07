import { Link } from 'react-router-dom'

export function NotFoundPage() {
  return (
    <div style={{ padding: '4rem', textAlign: 'center' }}>
      <h1>Page not found</h1>
      <p style={{ color: '#64748b' }}>That route doesn&apos;t exist in the course app.</p>
      <Link className="btn btn-primary" to="/">
        Go home
      </Link>
    </div>
  )
}