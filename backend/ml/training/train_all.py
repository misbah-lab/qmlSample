"""
QuantaHealth — Master Training Script
Run from backend/: python -m ml.training.train_all
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from ml.datasets.download_datasets import download_pima, download_parkinsons, generate_heart, generate_alzheimers
from ml.training.train_heart       import main as train_heart
from ml.training.train_diabetes    import main as train_diabetes
from ml.training.train_alzheimers  import main as train_alzheimers
from ml.training.train_parkinsons  import main as train_parkinsons

TASKS = [
    ("🫀  Heart Disease",   train_heart),
    ("🩸  Diabetes",        train_diabetes),
    ("🧠  Alzheimer's",     train_alzheimers),
    ("🤝  Parkinson's",     train_parkinsons),
]

if __name__ == "__main__":
    print("\n📦 Checking / downloading datasets...")
    download_pima(); download_parkinsons(); generate_heart(); generate_alzheimers()

    print("\n🚀 QuantaHealth — Training All Models")
    print("=" * 52)
    total = time.time()
    for name, fn in TASKS:
        print(f"\n{name}")
        t0 = time.time()
        fn()
        print(f"  ✅ Done in {time.time()-t0:.1f}s")

    print(f"\n{'='*52}")
    print(f"🎉 All models trained in {time.time()-total:.1f}s")
    print(f"📁 Saved in: backend/ml/saved_models/")
