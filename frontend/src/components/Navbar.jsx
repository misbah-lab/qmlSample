import { Link, useLocation } from 'react-router-dom'

export default function Navbar() {
  const { pathname } = useLocation()
  const links = [
    { to: '/', label: 'Home' },
    { to: '/history', label: 'History' },
    { to: '/about', label: 'About' },
  ]
  return (
    <nav style={{
      background: 'rgba(255,255,255,0.65)',
      backdropFilter: 'blur(16px)',
      borderBottom: '1px solid rgba(108,99,255,0.12)',
      position: 'sticky', top: 0, zIndex: 50,
    }}>
      <div style={{ maxWidth: 1100, margin: '0 auto', padding: '0 1.5rem', height: 64, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        {/* Logo */}
        <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: 10, textDecoration: 'none' }}>
          <div style={{
            width: 36, height: 36, borderRadius: 12,
            background: 'linear-gradient(135deg,#6c63ff,#a78bfa)',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontSize: 18, boxShadow: '0 4px 12px rgba(108,99,255,0.3)',
          }}>⚛️</div>
          <span style={{ fontWeight: 800, fontSize: 18, color: '#1e1b4b', letterSpacing: '-0.02em' }}>
            Quanta<span style={{ color: '#6c63ff' }}>Health</span>
          </span>
        </Link>

        {/* Links */}
        <div style={{ display: 'flex', gap: 4 }}>
          {links.map(({ to, label }) => (
            <Link key={to} to={to} style={{
              padding: '0.45rem 1rem', borderRadius: 50, textDecoration: 'none',
              fontSize: '0.875rem', fontWeight: 500,
              background: pathname === to ? 'rgba(108,99,255,0.12)' : 'transparent',
              color: pathname === to ? '#6c63ff' : '#6b7280',
              transition: 'all 0.15s',
            }}>{label}</Link>
          ))}
        </div>

        {/* Badge */}
        <div style={{
          display: 'flex', alignItems: 'center', gap: 6,
          background: 'rgba(108,99,255,0.08)', borderRadius: 50,
          padding: '0.35rem 0.9rem', fontSize: '0.75rem', color: '#6c63ff', fontWeight: 600,
        }}>
          🛡️ Your Health, Our Priority
        </div>
      </div>
    </nav>
  )
}
