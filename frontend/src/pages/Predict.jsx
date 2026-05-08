import { useState } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { DISEASE_MAP } from '../utils/diseases'
import { predict } from '../utils/api'
import { useResults } from '../hooks/useResults'

export default function Predict() {
  const { disease } = useParams()
  const navigate = useNavigate()
  const { setResults } = useResults()
  const config = DISEASE_MAP[disease]

  const [form, setForm] = useState({})
  const [mode, setMode] = useState('both') // 'classical' | 'quantum' | 'both'
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  if (!config) return (
    <div style={{ textAlign: 'center', padding: '4rem', color: '#6b7280' }}>
      Unknown disease. <Link to="/" style={{ color: '#6c63ff' }}>Go back</Link>
    </div>
  )

  const set = (key, val) => setForm(f => ({ ...f, [key]: val === '' ? '' : parseFloat(val) }))

  const fillExample = () => {
    const ex = {}
    config.fields.forEach(f => { ex[f.key] = parseFloat(f.placeholder) })
    setForm(ex)
  }

  const handleSubmit = async () => {
    setError(null)
    const missing = config.fields.filter(f => form[f.key] === undefined || form[f.key] === '')
    if (missing.length) { setError(`Please fill: ${missing.slice(0, 3).map(f => f.label).join(', ')}${missing.length > 3 ? '...' : ''}`); return }
    setLoading(true)
    try {
      const [cl, qt] = await Promise.allSettled([
        predict(disease, form, 'classical'),
        predict(disease, form, 'quantum'),
      ])
      setResults({
        disease: config,
        classical: cl.status === 'fulfilled' ? cl.value : null,
        quantum:   qt.status === 'fulfilled' ? qt.value : null,
        classicalError: cl.status === 'rejected' ? (cl.reason?.response?.data?.detail || 'Error') : null,
        quantumError:   qt.status === 'rejected' ? (qt.reason?.response?.data?.detail  || 'Not trained yet') : null,
      })
      navigate('/results')
    } catch (e) {
      setError(e?.response?.data?.detail || 'Prediction failed. Is the backend running on port 8000?')
    } finally {
      setLoading(false)
    }
  }

  // Split fields into two columns
  const half = Math.ceil(config.fields.length / 2)
  const col1 = config.fields.slice(0, half)
  const col2 = config.fields.slice(half)

  return (
    <div style={{ maxWidth: 860, margin: '0 auto', padding: '2rem 1.5rem' }}>

      {/* Back + header */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginBottom: '1.5rem' }}>
        <Link to="/" style={{
          textDecoration: 'none', background: 'rgba(255,255,255,0.7)',
          border: '1px solid rgba(108,99,255,0.15)', borderRadius: 12,
          padding: '0.5rem 1rem', fontSize: '0.82rem', color: '#6c63ff', fontWeight: 600,
          display: 'flex', alignItems: 'center', gap: 5,
        }}>← Back</Link>
        <div style={{
          width: 44, height: 44, borderRadius: 14, background: config.iconBg,
          display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22,
        }}>{config.icon}</div>
        <div>
          <h1 style={{ fontWeight: 800, fontSize: '1.3rem', color: '#1e1b4b' }}>{config.label} Prediction</h1>
          <p style={{ fontSize: '0.78rem', color: '#9ca3af' }}>{config.dataset}</p>
        </div>
        <button onClick={fillExample} style={{
          marginLeft: 'auto', background: 'none', border: `1.5px solid ${config.accent}`,
          borderRadius: 50, padding: '0.4rem 1rem', fontSize: '0.78rem',
          color: config.accent, fontWeight: 600, cursor: 'pointer',
        }}>Fill Example</button>
      </div>

      {/* Model mode toggle */}
      <div className="glass-card" style={{ padding: '1rem 1.25rem', marginBottom: '1.25rem', display: 'flex', alignItems: 'center', gap: 10 }}>
        <span style={{ fontSize: '0.8rem', color: '#6b7280', fontWeight: 600, marginRight: 4 }}>Run:</span>
        {[['both','⚛️ Classical + Quantum'],['classical','🖥 Classical Only'],['quantum','⚛️ Quantum Only']].map(([val, label]) => (
          <button key={val} onClick={() => setMode(val)} style={{
            padding: '0.4rem 0.9rem', borderRadius: 50, fontSize: '0.78rem', fontWeight: 600, cursor: 'pointer', border: 'none',
            background: mode === val ? config.accent : 'rgba(108,99,255,0.08)',
            color: mode === val ? 'white' : '#6c63ff',
            transition: 'all 0.15s',
          }}>{label}</button>
        ))}
      </div>

      {/* Form card */}
      <div className="glass-card" style={{ padding: '1.75rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1.25rem' }}>
          <h2 style={{ fontWeight: 700, fontSize: '1rem', color: '#1e1b4b' }}>Patient Parameters</h2>
          <div style={{ display: 'flex', gap: 8 }}>
            <div style={{ fontSize: '0.72rem', background: config.accentLight, color: config.accent, borderRadius: 50, padding: '0.3rem 0.8rem', fontWeight: 600 }}>
              Classical: {config.classical}
            </div>
            <div style={{ fontSize: '0.72rem', background: '#f5f3ff', color: '#7c3aed', borderRadius: 50, padding: '0.3rem 0.8rem', fontWeight: 600 }}>
              Quantum: {config.quantum}
            </div>
          </div>
        </div>

        {/* Two column grid */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.85rem 1.5rem' }}>
          {config.fields.map(f => (
            <div key={f.key}>
              <label className="label" style={{ color: config.accent }}>{f.label}</label>
              <input
                type="number"
                min={f.min} max={f.max} step={f.step || '1'}
                placeholder={f.placeholder}
                value={form[f.key] ?? ''}
                onChange={e => set(f.key, e.target.value)}
                className="input-field"
                style={{ borderColor: form[f.key] !== undefined && form[f.key] !== '' ? `${config.accent}60` : undefined }}
              />
            </div>
          ))}
        </div>

        {/* Error */}
        {error && (
          <div style={{ marginTop: '1rem', background: '#fef2f2', border: '1px solid #fecaca', borderRadius: 12, padding: '0.75rem 1rem', fontSize: '0.83rem', color: '#dc2626', display: 'flex', alignItems: 'center', gap: 8 }}>
            ⚠️ {error}
          </div>
        )}

        {/* Submit */}
        <div style={{ marginTop: '1.5rem', display: 'flex', gap: 10 }}>
          <button className="btn-primary" onClick={handleSubmit} disabled={loading} style={{ flex: 1, fontSize: '0.95rem', padding: '0.85rem' }}>
            {loading ? '⏳ Running Models...' : `⚛️ Run ${mode === 'both' ? 'Classical + Quantum' : mode === 'quantum' ? 'Quantum' : 'Classical'} Prediction`}
          </button>
        </div>
      </div>

      {/* Disclaimer */}
      <p style={{ textAlign: 'center', marginTop: '1rem', fontSize: '0.73rem', color: '#9ca3af' }}>
        🔒 Secure · Private · Confidential — For educational/research purposes only. Not a substitute for medical advice.
      </p>
    </div>
  )
}
