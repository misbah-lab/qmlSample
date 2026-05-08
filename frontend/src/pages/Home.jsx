import { useNavigate } from 'react-router-dom'
import { DISEASES } from '../utils/diseases'

export default function Home() {
  const navigate = useNavigate()

  return (
    <div style={{ maxWidth: 900, margin: '0 auto', padding: '3rem 1.5rem' }}>

      {/* Hero */}
      <div style={{ textAlign: 'center', marginBottom: '2.5rem' }}>
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: 8, background: 'rgba(108,99,255,0.1)', borderRadius: 50, padding: '0.4rem 1rem', marginBottom: '1.2rem', fontSize: '0.78rem', fontWeight: 600, color: '#6c63ff' }}>
          ⚛️ Quantum Machine Learning · 4 Disease Domains
        </div>
        <h1 style={{ fontSize: 'clamp(2rem,5vw,3rem)', fontWeight: 800, color: '#1e1b4b', letterSpacing: '-0.03em', lineHeight: 1.15, marginBottom: '0.75rem' }}>
          QML: Multi-Disease<br />
          <span style={{ color: '#6c63ff' }}>Prediction System</span>
        </h1>
        <p style={{ color: '#6b7280', fontSize: '1rem', maxWidth: 480, margin: '0 auto', lineHeight: 1.6 }}>
          Advance your health insights with Quantum Machine Learning for early disease prediction and better care.
        </p>
      </div>

      {/* Disease Cards Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '1rem', marginBottom: '1rem' }}>
        {DISEASES.map(d => (
          <button
            key={d.id}
            onClick={() => navigate(`/predict/${d.id}`)}
            className="disease-card"
            style={{ textAlign: 'left', border: 'none', width: '100%' }}
          >
            <div style={{ display: 'flex', alignItems: 'flex-start', gap: 14 }}>
              {/* Icon */}
              <div style={{
                width: 52, height: 52, borderRadius: 16, flexShrink: 0,
                background: d.iconBg,
                display: 'flex', alignItems: 'center', justifyContent: 'center',
                fontSize: 24, boxShadow: `0 4px 14px ${d.accent}30`,
              }}>
                {d.icon}
              </div>
              {/* Text */}
              <div style={{ flex: 1 }}>
                <p style={{ fontWeight: 700, fontSize: '1rem', color: d.accent, marginBottom: 3 }}>{d.label}</p>
                <p style={{ fontSize: '0.8rem', color: '#6b7280', lineHeight: 1.4, marginBottom: 10 }}>{d.desc}</p>
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: '0.75rem', color: '#9ca3af' }}>
                  <span style={{ background: d.accentLight, color: d.accent, borderRadius: 50, width: 22, height: 22, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 12, fontWeight: 700 }}>→</span>
                  <span>Run Prediction</span>
                </div>
              </div>
            </div>
          </button>
        ))}
      </div>

      {/* PDF Upload Card */}
      <div className="glass-card" style={{ padding: '1.25rem 1.5rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          <div style={{ width: 44, height: 44, background: 'linear-gradient(135deg,#fbbf24,#f59e0b)', borderRadius: 12, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 20, flexShrink: 0 }}>
            📄
          </div>
          <div>
            <p style={{ fontWeight: 700, color: '#6c63ff', fontSize: '0.95rem' }}>Upload Medical Report (PDF)</p>
            <p style={{ fontSize: '0.78rem', color: '#9ca3af', marginTop: 2 }}>Upload your medical report in PDF format for AI analysis</p>
          </div>
        </div>
        <button className="btn-primary" style={{ whiteSpace: 'nowrap', display: 'flex', alignItems: 'center', gap: 6 }}>
          ⬆️ Upload PDF
        </button>
      </div>

      {/* Footer note */}
      <div style={{ textAlign: 'center', marginTop: '1.5rem', fontSize: '0.75rem', color: '#9ca3af', display: 'flex', justifyContent: 'center', gap: 16 }}>
        <span>🔒 Secure</span>
        <span>•</span>
        <span>🔏 Private</span>
        <span>•</span>
        <span>📋 Confidential</span>
      </div>
    </div>
  )
}
