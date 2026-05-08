import { useNavigate, Link } from 'react-router-dom'
import { useResults } from '../hooks/useResults'
import { RadialBarChart, RadialBar, ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, Cell } from 'recharts'

function RiskBadge({ level }) {
  const styles = {
    Low:      { background: '#f0fdf4', color: '#16a34a', border: '1px solid #bbf7d0' },
    Moderate: { background: '#fffbeb', color: '#d97706', border: '1px solid #fde68a' },
    High:     { background: '#fef2f2', color: '#dc2626', border: '1px solid #fecaca' },
  }
  const icons = { Low: '✅', Moderate: '⚠️', High: '🚨' }
  const s = styles[level] || styles.Moderate
  return (
    <span style={{ ...s, borderRadius: 50, padding: '0.35rem 1rem', fontSize: '0.85rem', fontWeight: 700, display: 'inline-flex', alignItems: 'center', gap: 5 }}>
      {icons[level]} {level} Risk
    </span>
  )
}

function Gauge({ prob, accent }) {
  const pct = Math.round(prob * 100)
  return (
    <div style={{ position: 'relative', width: 140, height: 140, margin: '0 auto' }}>
      <ResponsiveContainer width="100%" height="100%">
        <RadialBarChart cx="50%" cy="50%" innerRadius="62%" outerRadius="88%"
          startAngle={210} endAngle={-30} data={[{ value: pct }]}>
          <RadialBar dataKey="value" cornerRadius={8} fill={accent} background={{ fill: '#f3f0ff' }} />
        </RadialBarChart>
      </ResponsiveContainer>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
        <span style={{ fontSize: '2rem', fontWeight: 800, color: '#1e1b4b' }}>{pct}%</span>
        <span style={{ fontSize: '0.7rem', color: '#9ca3af' }}>probability</span>
      </div>
    </div>
  )
}

function ModelCard({ result, error, label, icon, accent, accentLight }) {
  if (!result) return (
    <div className="glass-card" style={{ padding: '2rem', textAlign: 'center', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: 300 }}>
      <div style={{ fontSize: 36, marginBottom: 12 }}>{icon}</div>
      <p style={{ fontWeight: 700, color: '#6b7280', fontSize: '0.95rem' }}>{label}</p>
      <p style={{ fontSize: '0.78rem', color: '#9ca3af', marginTop: 6 }}>{error || 'Not available'}</p>
    </div>
  )

  const shap = result.shap_explanation || []
  const riskColor = { Low: '#16a34a', Moderate: '#d97706', High: '#dc2626' }[result.risk_level] || accent

  return (
    <div className="glass-card" style={{ padding: '1.5rem' }}>
      {/* Header */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: '1.25rem' }}>
        <span style={{ fontSize: 18 }}>{icon}</span>
        <span style={{ fontWeight: 700, color: accent, fontSize: '0.95rem' }}>{label}</span>
        <span style={{ marginLeft: 'auto', fontSize: '0.7rem', color: '#9ca3af', maxWidth: 120, textAlign: 'right', lineHeight: 1.3 }}>{result.model_name}</span>
      </div>

      {/* Gauge */}
      <Gauge prob={result.probability} accent={riskColor} />

      {/* Risk badge */}
      <div style={{ textAlign: 'center', margin: '1rem 0 0.5rem' }}>
        <RiskBadge level={result.risk_level} />
      </div>

      {/* Prediction text */}
      <p style={{ textAlign: 'center', fontSize: '0.8rem', color: '#6b7280', marginBottom: '1rem' }}>
        {result.prediction === 1 ? '⚠️ Disease risk detected' : '✅ Low disease risk'}
      </p>

      {/* Circuit info (quantum) */}
      {result.circuit_info && (
        <div style={{ background: '#f5f3ff', borderRadius: 12, padding: '0.85rem', marginBottom: '1rem' }}>
          <p style={{ fontSize: '0.73rem', fontWeight: 700, color: '#7c3aed', marginBottom: 8, textTransform: 'uppercase', letterSpacing: '0.05em' }}>Circuit Info</p>
          {Object.entries(result.circuit_info).map(([k, v]) => (
            <div key={k} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', marginBottom: 3 }}>
              <span style={{ color: '#9ca3af' }}>{k}</span>
              <span style={{ color: '#7c3aed', fontWeight: 600, fontFamily: 'monospace' }}>{String(v)}</span>
            </div>
          ))}
        </div>
      )}

      {/* SHAP */}
      {shap.length > 0 && (
        <div>
          <p style={{ fontSize: '0.73rem', fontWeight: 700, color: '#6b7280', marginBottom: 8, textTransform: 'uppercase', letterSpacing: '0.05em' }}>Top Risk Factors (SHAP)</p>
          {shap.slice(0, 5).map((s, i) => (
            <div key={i} style={{ marginBottom: 8 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 3 }}>
                <span style={{ fontSize: '0.78rem', color: '#374151', fontWeight: 500 }}>{s.feature}</span>
                <span style={{ fontSize: '0.75rem', color: s.shap_value > 0 ? '#dc2626' : '#16a34a', fontWeight: 600 }}>
                  {s.shap_value > 0 ? '↑' : '↓'} {Math.abs(s.shap_value).toFixed(3)}
                </span>
              </div>
              <div style={{ height: 5, background: '#e5e7eb', borderRadius: 9999 }}>
                <div style={{
                  height: '100%', borderRadius: 9999,
                  background: s.shap_value > 0 ? '#ef4444' : '#22c55e',
                  width: `${Math.min(100, Math.abs(s.shap_value) * 300)}%`,
                  transition: 'width 0.4s ease',
                }} />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default function Results() {
  const { results } = useResults()
  const navigate = useNavigate()

  if (!results) return (
    <div style={{ textAlign: 'center', padding: '5rem', color: '#6b7280' }}>
      No results yet. <Link to="/" style={{ color: '#6c63ff', fontWeight: 600 }}>Run a prediction</Link>
    </div>
  )

  const { disease, classical, quantum, classicalError, quantumError } = results

  return (
    <div style={{ maxWidth: 900, margin: '0 auto', padding: '2rem 1.5rem' }}>

      {/* Header */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginBottom: '1.75rem' }}>
        <button onClick={() => navigate(-1)} style={{
          background: 'rgba(255,255,255,0.7)', border: '1px solid rgba(108,99,255,0.15)',
          borderRadius: 12, padding: '0.5rem 1rem', fontSize: '0.82rem', color: '#6c63ff',
          fontWeight: 600, cursor: 'pointer',
        }}>← Back</button>
        <div style={{ width: 44, height: 44, borderRadius: 14, background: disease.iconBg, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22 }}>
          {disease.icon}
        </div>
        <div>
          <h1 style={{ fontWeight: 800, fontSize: '1.3rem', color: '#1e1b4b' }}>{disease.label} — Results</h1>
          <p style={{ fontSize: '0.78rem', color: '#9ca3af' }}>Classical vs Quantum comparison</p>
        </div>
      </div>

      {/* Side by side */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1.25rem', marginBottom: '1.25rem' }}>
        <ModelCard result={classical} error={classicalError} label="Classical ML" icon="🖥️" accent="#6c63ff" accentLight="#f5f3ff" />
        <ModelCard result={quantum}   error={quantumError}   label="Quantum ML"  icon="⚛️" accent="#7c3aed" accentLight="#f5f3ff" />
      </div>

      {/* Comparison bar */}
      {classical && quantum && (
        <div className="glass-card" style={{ padding: '1.25rem 1.5rem', marginBottom: '1.25rem' }}>
          <p style={{ fontWeight: 700, fontSize: '0.88rem', color: '#1e1b4b', marginBottom: '1rem' }}>Probability Comparison</p>
          <ResponsiveContainer width="100%" height={75}>
            <BarChart layout="vertical" data={[
              { name: 'Classical', v: Math.round(classical.probability * 100) },
              { name: 'Quantum',   v: Math.round(quantum.probability   * 100) },
            ]} margin={{ left: 10, right: 40 }}>
              <XAxis type="number" domain={[0, 100]} tick={{ fill: '#9ca3af', fontSize: 11 }} unit="%" />
              <YAxis type="category" dataKey="name" tick={{ fill: '#6b7280', fontSize: 12 }} width={72} />
              <Tooltip formatter={v => [`${v}%`, 'Risk Probability']} contentStyle={{ borderRadius: 10, border: '1px solid #e5e7eb', fontSize: 12 }} />
              <Bar dataKey="v" radius={[0, 8, 8, 0]}>
                <Cell fill="#6c63ff" />
                <Cell fill="#7c3aed" />
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}

      {/* Disclaimer */}
      <div style={{ background: '#fffbeb', border: '1px solid #fde68a', borderRadius: 14, padding: '0.85rem 1.25rem', fontSize: '0.78rem', color: '#92400e' }}>
        ⚠️ This tool is for <strong>educational and research purposes only</strong>. It is not a substitute for professional medical diagnosis. Always consult a qualified healthcare provider.
      </div>

      {/* Actions */}
      <div style={{ display: 'flex', gap: 10, marginTop: '1rem' }}>
        <Link to="/" className="btn-primary" style={{ textDecoration: 'none', flex: 1, textAlign: 'center' }}>Run Another Prediction</Link>
        <Link to="/history" style={{ textDecoration: 'none', flex: 1, textAlign: 'center', background: 'rgba(255,255,255,0.7)', border: '1.5px solid rgba(108,99,255,0.2)', borderRadius: 50, padding: '0.75rem', fontSize: '0.875rem', fontWeight: 600, color: '#6c63ff' }}>
          View History
        </Link>
      </div>
    </div>
  )
}
