# QuantaHealth ⚛️🧬
**QML Multi-Disease Prediction System**
> Major Project Phase-1 · Dept. of ISE, GSSSIETW Mysuru  
> Team: Misbah Mehmood · Sana Anjum · Spoorthy T P · Vasudha P  
> Guide: Miss Manasa H R

---

## 🚀 Setup on Windows (Git Bash in VS Code)

### Step 1 — Backend
Open Git Bash terminal in VS Code, `cd` to the project root:

```bash
cd backend
python -m venv venv
source venv/Scripts/activate        # Git Bash on Windows
pip install -r requirements.txt
cp .env.example .env
```

### Step 2 — Download Datasets + Train Models
```bash
python -m ml.datasets.download_datasets   # downloads/generates all 4 datasets
python -m ml.training.train_all           # trains classical + quantum models (~10-20 min)
```

### Step 3 — Start Backend
```bash
uvicorn api.main:app --reload --port 8000
```
API docs → http://localhost:8000/docs

### Step 4 — Frontend (new terminal)
```bash
cd frontend
npm install
npm run dev
```
App → http://localhost:5173

---

## 🧠 Model Summary

| Disease | Dataset | Classical | Quantum |
|---------|---------|-----------|---------|
| Heart Disease | UCI Cleveland (303) | XGBoost + RF | VQC · ZZFeatureMap |
| Diabetes | PIMA Indians (768) | XGBoost + SMOTE | BQN · Amplitude Enc. |
| Alzheimer's | OASIS MRI (373) | XGBoost + GBM | MVQC · Amplitude Enc. |
| Parkinson's | UCI Speech (195) | Random Forest | VQC-SPSA · Angle Emb. |

---

## 📁 Project Structure
```
quantahealth/
├── backend/
│   ├── api/
│   │   ├── main.py              ← FastAPI app
│   │   ├── routes/              ← heart, diabetes, alzheimers, parkinsons, history
│   │   └── schemas/             ← Pydantic input models
│   ├── core/config.py           ← Settings
│   ├── db/                      ← SQLite + SQLAlchemy models
│   ├── ml/
│   │   ├── inference.py         ← Shared model loader + SHAP
│   │   ├── training/            ← train_all.py + per-disease trainers
│   │   └── datasets/            ← Auto-download + synthetic data
│   └── requirements.txt
└── frontend/
    └── src/
        ├── pages/               ← Home, Predict, Results, History, About
        ├── components/          ← Navbar
        ├── hooks/               ← useResults context
        └── utils/               ← api.js, diseases.js (field configs)
```

## ⚡ Tech Stack
**Frontend:** React 18 · Vite · TailwindCSS · Recharts  
**Backend:** FastAPI · SQLAlchemy · aiosqlite  
**Classical ML:** XGBoost · RandomForest · GradientBoosting · SMOTE  
**Quantum ML:** PennyLane · VQC · BQN · MVQC · SPSA optimizer  
**Explainability:** SHAP
