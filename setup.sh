#!/bin/bash
# QuantaHealth — Full Setup Script
# Run once from the project root: bash setup.sh

set -e
echo ""
echo "═══════════════════════════════════════════"
echo "  🧬 QuantaHealth — Setup"
echo "═══════════════════════════════════════════"

# ── Backend ─────────────────────────────────────
echo ""
echo "📦 Setting up Python backend..."
cd backend

python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install --upgrade pip -q
pip install -r requirements.txt

# Copy .env
[ ! -f .env ] && cp .env.example .env && echo "✅ Created backend/.env"

# Download / generate datasets
echo ""
echo "📥 Downloading datasets..."
python -m ml.datasets.download_datasets

# Train all models
echo ""
echo "🧠 Training models (this takes a few minutes)..."
python -m ml.training.train_all

cd ..

# ── Frontend ─────────────────────────────────────
echo ""
echo "⚛️  Setting up React frontend..."
cd frontend
npm install
cd ..

echo ""
echo "═══════════════════════════════════════════"
echo "  ✅ Setup complete!"
echo ""
echo "  Start backend:   cd backend && uvicorn api.main:app --reload"
echo "  Start frontend:  cd frontend && npm run dev"
echo ""
echo "  API Docs:        http://localhost:8000/docs"
echo "  App:             http://localhost:5173"
echo "═══════════════════════════════════════════"
echo ""
