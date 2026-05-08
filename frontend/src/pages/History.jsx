import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { getHistory } from '../utils/api'

export default function History() {
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError]     = useState(null)

  useEffect(() => {
    getHistory().then(setRecords).catch(() => setError('Could not load history. Is the backend running?')).finally(() => setLoading(false))
  }, [])

  const riskStyle = { Low: { color: '#16a34a' }, Moderate: { color: '#d97706' }, High: { color: '#dc2626' } }

  return (
    <div style={{ maxWidth: 760, margin: '0 auto', padding: '2rem 1.5rem' }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1.5rem' }}>
        <h1 style={{ fontWeight: 800, fontSize: '1.4rem', color: '#1e1b4b' }}>🕐 Prediction History</h1>
        <span style={{ fontSize: '0.8rem', color: '#9ca3af' }}>{records.length} records</span>
      </div>

      {loading && <div className="glass-card" style={{ padding: '3rem', textAlign: 'center', color: '#9ca3af' }}>Loading...</div>}

      {error && <div style={{ background: '#fef2f2', border: '1px solid #fecaca', borderRadius: 14, padding: '1rem', color: '#dc2626', fontSize: '0.85rem' }}>⚠️ {error}</div>}

      {!loading && !error && records.length === 0 && (
        <div className="glass-card" style={{ padding: '3rem', textAlign: 'center' }}>
          <p style={{ color: '#9ca3af', marginBottom: 12 }}>No predictions yet.</p>
          <Link to="/" className="btn-primary" style={{ textDecoration: 'none', display: 'inline-block' }}>Run First Prediction</Link>
        </div>
      )}

      <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
        {records.map(r => (
          <div key={r.id} className="glass-card" style={{ padding: '1rem 1.25rem', display: 'flex', alignItems: 'center', gap: 14 }}>
            <div style={{ width: 40, height: 40, borderRadius: 12, background: r.model_type === 'Quantum' ? 'linear-gradient(135deg,#a78bfa,#7c3aed)' : 'linear-gradient(135deg,#6c63ff,#4f46e5)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 18, flexShrink: 0 }}>
              {r.model_type === 'Quantum' ? '⚛️' : '🖥️'}
            </div>
            <div style={{ flex: 1 }}>
              <p style={{ fontWeight: 700, fontSize: '0.9rem', color: '#1e1b4b' }}>{r.disease}</p>
              <p style={{ fontSize: '0.75rem', color: '#9ca3af' }}>{r.model_type} · {r.model_name || ''}</p>
            </div>
            <div style={{ textAlign: 'right' }}>
              <p style={{ fontWeight: 700, fontSize: '0.9rem', ...(riskStyle[r.risk_level] || {}) }}>{r.risk_level} Risk</p>
              <p style={{ fontSize: '0.75rem', color: '#9ca3af' }}>{Math.round(r.probability * 100)}%</p>
            </div>
            <div style={{ textAlign: 'right', minWidth: 90 }}>
              <p style={{ fontSize: '0.72rem', color: '#d1d5db' }}>{new Date(r.created_at).toLocaleString()}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
