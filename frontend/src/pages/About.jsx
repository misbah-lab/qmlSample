const TEAM = [
  { name: 'Misbah Mehmood', usn: '4GW23IS026', initial: 'M' },
  { name: 'Sana Anjum',     usn: '4GW23IS040', initial: 'S' },
  { name: 'Spoorthy T P',   usn: '4GW23IS051', initial: 'S' },
  { name: 'Vasudha P',      usn: '4GW23IS061', initial: 'V' },
]

const PAPERS = [
  { id:1,  tag:'Diabetes',     title:'HQML: Hybrid QC-ML for Early Diagnosis of Chronic Diseases',                          authors:'Al Khan',                    year:2026, venue:'arXiv cs.LG' },
  { id:2,  tag:'DR',           title:'U-Net Segmentation & Ensemble for Diabetic Retinopathy Staging',                     authors:'Ghose, Armstrong & Sazzad',  year:2025, venue:'IEEE Access' },
  { id:3,  tag:"Alzheimer's",  title:"Predictive Modeling for Alzheimer's Disease: ML & DL Approach",                     authors:'Alim, Jeem & Radif',         year:2025, venue:'IEEE Access' },
  { id:4,  tag:"Alzheimer's",  title:"MRI-Based Alzheimer's Detection Using Attention-Guided Hybrid Ensemble",             authors:'Raju & Jagadesh',            year:2025, venue:'Elsevier BSPC' },
  { id:5,  tag:"Parkinson's",  title:"Hybrid Quantum-Classical AI Framework for Parkinson's Prediction",                  authors:'Bandyopadhyay et al.',       year:2025, venue:'Springer NCA' },
  { id:6,  tag:"Parkinson's",  title:"Multimodal AI for Parkinson's via Keystroke & Handwriting Analysis",               authors:'Mani & Reddy',               year:2025, venue:'Elsevier ESWA' },
  { id:7,  tag:'Neuro',        title:'QSVM for Early Detection of Neurodegenerative Disorders via Brain Imaging',         authors:'Akinrotimi et al.',          year:2025, venue:'IEEE JBHI' },
  { id:8,  tag:'Heart',        title:'Hybrid Quantum-Classical Learning for Heart Disease Prediction',                     authors:'Reddy et al.',               year:2025, venue:'IEEE TQE' },
  { id:9,  tag:'Heart',        title:'Quantum & Classical Learning for Heart Disease Detection',                           authors:'Miloud-Aouidate',            year:2025, venue:'arXiv quant-ph' },
  { id:10, tag:'Multi',        title:'QEDL-Health: Quantum-Enhanced Deep Learning for Smart Healthcare',                  authors:'Rajesh, Bargunan et al.',    year:2025, venue:'IEEE JBHI' },
  { id:11, tag:"Alzheimer's",  title:"Enhanced Variational Quantum Networks for Early Alzheimer's Detection",             authors:'Samsudeen et al.',           year:2025, venue:'Springer QIP' },
  { id:12, tag:"Parkinson's",  title:"ML Approach for Parkinson's via Quantum Computing Techniques",                      authors:'Arpitha K et al.',           year:2024, venue:'IEEE ICCES' },
  { id:13, tag:'Heart',        title:'Comparative Analysis of Quantum & Classical Algorithms for Heart Disease',          authors:'Sathya S & Madhumathi R',    year:2024, venue:'Elsevier CBM' },
  { id:14, tag:'Diabetes',     title:'Diabetes Prediction Using Quantum Neurons with Hypercomplex Preprocessing',         authors:'Monteiro & de Paula Neto',   year:2021, venue:'IEEE TNNLS' },
]

const tagColor = {
  Heart:      { bg:'#fff1f2', color:'#e11d48' },
  Diabetes:   { bg:'#fffbeb', color:'#d97706' },
  DR:         { bg:'#fff7ed', color:'#ea580c' },
  "Alzheimer's": { bg:'#f5f3ff', color:'#7c3aed' },
  "Parkinson's": { bg:'#f0fdf4', color:'#16a34a' },
  Neuro:      { bg:'#eff6ff', color:'#2563eb' },
  Multi:      { bg:'#f0fdfa', color:'#0d9488' },
}

export default function About() {
  return (
    <div style={{ maxWidth: 820, margin: '0 auto', padding: '2rem 1.5rem' }}>
      <h1 style={{ fontWeight: 800, fontSize: '1.5rem', color: '#1e1b4b', marginBottom: 4 }}>About QuantaHealth</h1>
      <p style={{ color: '#9ca3af', fontSize: '0.85rem', marginBottom: '2rem' }}>Major Project Phase-1 · Dept. of ISE, GSSSIETW Mysuru</p>

      {/* Team */}
      <section style={{ marginBottom: '2.5rem' }}>
        <h2 style={{ fontWeight: 700, fontSize: '0.8rem', color: '#6c63ff', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '1rem' }}>Team</h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '0.75rem', marginBottom: '0.75rem' }}>
          {TEAM.map(m => (
            <div key={m.usn} className="glass-card" style={{ padding: '1.25rem', textAlign: 'center' }}>
              <div style={{ width: 44, height: 44, borderRadius: '50%', background: 'linear-gradient(135deg,#6c63ff,#a78bfa)', margin: '0 auto 10px', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 800, color: 'white', fontSize: '1.1rem' }}>
                {m.initial}
              </div>
              <p style={{ fontWeight: 700, fontSize: '0.82rem', color: '#1e1b4b' }}>{m.name}</p>
              <p style={{ fontSize: '0.7rem', color: '#9ca3af', fontFamily: 'monospace', marginTop: 3 }}>{m.usn}</p>
            </div>
          ))}
        </div>
        <div className="glass-card" style={{ padding: '0.75rem 1.25rem', textAlign: 'center' }}>
          <p style={{ fontSize: '0.82rem', color: '#6b7280' }}>Guide: <strong style={{ color: '#1e1b4b' }}>Miss Manasa H R</strong> · Assistant Professor, Dept. of ISE</p>
        </div>
      </section>

      {/* Literature */}
      <section style={{ marginBottom: '2.5rem' }}>
        <h2 style={{ fontWeight: 700, fontSize: '0.8rem', color: '#6c63ff', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '1rem' }}>Literature Survey — 14 Papers</h2>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          {PAPERS.map(p => {
            const tc = tagColor[p.tag] || tagColor.Multi
            return (
              <div key={p.id} className="glass-card" style={{ padding: '0.9rem 1.25rem', display: 'flex', gap: 12, alignItems: 'flex-start' }}>
                <span style={{ fontSize: '0.72rem', color: '#d1d5db', fontFamily: 'monospace', minWidth: 20, marginTop: 2 }}>{p.id}.</span>
                <div style={{ flex: 1 }}>
                  <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginBottom: 5, alignItems: 'center' }}>
                    <span style={{ ...tc, borderRadius: 50, padding: '0.2rem 0.6rem', fontSize: '0.68rem', fontWeight: 700 }}>{p.tag}</span>
                    <span style={{ fontSize: '0.7rem', color: '#9ca3af' }}>{p.year}</span>
                    <span style={{ fontSize: '0.7rem', color: '#d1d5db' }}>·</span>
                    <span style={{ fontSize: '0.7rem', color: '#9ca3af' }}>{p.venue}</span>
                  </div>
                  <p style={{ fontSize: '0.85rem', fontWeight: 600, color: '#1e1b4b', lineHeight: 1.4, marginBottom: 3 }}>{p.title}</p>
                  <p style={{ fontSize: '0.75rem', color: '#9ca3af' }}>{p.authors}</p>
                </div>
              </div>
            )
          })}
        </div>
      </section>

      {/* Stack */}
      <section>
        <h2 style={{ fontWeight: 700, fontSize: '0.8rem', color: '#6c63ff', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '1rem' }}>Tech Stack</h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '0.75rem' }}>
          {[
            ['⚛️ Frontend', 'React 18 · Vite · TailwindCSS · Recharts'],
            ['🚀 Backend',  'FastAPI · SQLAlchemy · aiosqlite'],
            ['🤖 Classical','XGBoost · RandomForest · CatBoost · SMOTE'],
            ['⚛️ Quantum',  'PennyLane · VQC · BQN · MVQC · SPSA'],
            ['🔍 Explain',  'SHAP · LIME'],
            ['📊 Datasets', 'UCI Cleveland · PIMA · OASIS · UCI Speech'],
          ].map(([k, v]) => (
            <div key={k} className="glass-card" style={{ padding: '1rem' }}>
              <p style={{ fontWeight: 700, fontSize: '0.82rem', color: '#6c63ff', marginBottom: 4 }}>{k}</p>
              <p style={{ fontSize: '0.78rem', color: '#6b7280', lineHeight: 1.5 }}>{v}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  )
}
