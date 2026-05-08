"""
QuantaHealth — Auto Dataset Downloader
Run: python -m ml.datasets.download_datasets
"""
import os, urllib.request, numpy as np, pandas as pd
from pathlib import Path

DIR = Path(__file__).parent

def log(m): print(f"  {m}")

def download_pima():
    out = DIR / "diabetes.csv"
    if out.exists(): log("✅ diabetes.csv exists"); return
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
    cols = "Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome"
    log("⬇  Downloading PIMA Diabetes...")
    try:
        urllib.request.urlretrieve(url, DIR / "_tmp.csv")
        rows = (DIR / "_tmp.csv").read_text()
        out.write_text(cols + "\n" + rows)
        (DIR / "_tmp.csv").unlink()
        log(f"✅ diabetes.csv saved")
    except Exception as e:
        log(f"⚠️  Download failed ({e}) — generating synthetic...")
        _syn_diabetes(out)

def download_parkinsons():
    out = DIR / "parkinsons.csv"
    if out.exists(): log("✅ parkinsons.csv exists"); return
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/parkinsons/parkinsons.data"
    log("⬇  Downloading UCI Parkinson's...")
    try:
        urllib.request.urlretrieve(url, out)
        log(f"✅ parkinsons.csv saved")
    except Exception as e:
        log(f"⚠️  Download failed ({e}) — generating synthetic...")
        _syn_parkinsons(out)

def generate_heart():
    out = DIR / "heart.csv"
    if out.exists(): log("✅ heart.csv exists"); return
    log("⚙  Generating synthetic Heart Disease dataset...")
    np.random.seed(42); n = 303
    t = np.random.choice([0,1], n, p=[0.46,0.54])
    pd.DataFrame({
        "age": np.random.randint(29,78,n).astype(float),
        "sex": np.random.choice([0,1],n,p=[0.32,0.68]),
        "cp":  np.random.choice([0,1,2,3],n,p=[0.47,0.17,0.28,0.08]),
        "trestbps": np.clip(np.random.normal(131,17,n),94,200).astype(float),
        "chol":     np.clip(np.random.normal(246,51,n),126,564).astype(float),
        "fbs":      np.random.choice([0,1],n,p=[0.85,0.15]),
        "restecg":  np.random.choice([0,1,2],n,p=[0.5,0.48,0.02]),
        "thalach":  np.clip(np.random.normal(150,22,n),71,202).astype(float),
        "exang":    np.random.choice([0,1],n,p=[0.68,0.32]),
        "oldpeak":  np.clip(np.random.exponential(1.0,n),0,6.2).round(1),
        "slope":    np.random.choice([0,1,2],n,p=[0.07,0.47,0.46]),
        "ca":       np.random.choice([0,1,2,3,4],n,p=[0.58,0.22,0.12,0.07,0.01]),
        "thal":     np.random.choice([0,1,2,3],n,p=[0.01,0.07,0.72,0.20]),
        "num": t,
    }).to_csv(out, index=False)
    log(f"✅ heart.csv saved (synthetic — replace with real UCI data)")

def generate_alzheimers():
    out = DIR / "alzheimers.csv"
    if out.exists(): log("✅ alzheimers.csv exists"); return
    log("⚙  Generating synthetic Alzheimer's dataset...")
    np.random.seed(42); n = 373
    g = np.random.choice([0,1],n,p=[0.58,0.42])
    pd.DataFrame({
        "Age":  np.random.randint(60,98,n).astype(float),
        "Educ": np.random.randint(1,5,n),
        "SES":  np.random.randint(1,5,n),
        "MMSE": np.where(g==0, np.clip(np.random.normal(29,1,n),26,30), np.clip(np.random.normal(24,4,n),14,30)).astype(float),
        "CDR":  np.where(g==0, np.zeros(n), np.random.choice([0.5,1.0,2.0],n,p=[0.6,0.3,0.1])),
        "eTIV": np.clip(np.random.normal(1485,175,n),1100,1900).astype(float),
        "nWBV": np.clip(np.random.normal(0.74,0.05,n),0.64,0.90).round(4),
        "ASF":  np.clip(np.random.normal(1.19,0.14,n),0.88,1.58).round(4),
        "Group": g,
    }).to_csv(out, index=False)
    log(f"✅ alzheimers.csv saved (synthetic — replace with real OASIS data)")

def _syn_diabetes(out):
    np.random.seed(0); n = 768
    y = np.random.choice([0,1],n,p=[0.65,0.35])
    pd.DataFrame({
        "Pregnancies": np.random.randint(0,17,n).astype(float),
        "Glucose":     np.where(y, np.random.normal(141,31,n), np.random.normal(110,26,n)).clip(44,199),
        "BloodPressure": np.random.normal(72,12,n).clip(24,122),
        "SkinThickness": np.random.normal(29,15,n).clip(7,99),
        "Insulin":     np.random.exponential(80,n).clip(14,846),
        "BMI":         np.random.normal(32,7,n).clip(18,67),
        "DiabetesPedigreeFunction": np.random.exponential(0.47,n).clip(0.08,2.42),
        "Age":         np.random.randint(21,81,n).astype(float),
        "Outcome":     y,
    }).to_csv(out, index=False)

def _syn_parkinsons(out):
    np.random.seed(1); n = 195
    s = np.random.choice([0,1],n,p=[0.25,0.75])
    cols = ["name","MDVP:Fo(Hz)","MDVP:Fhi(Hz)","MDVP:Flo(Hz)","MDVP:Jitter(%)","MDVP:Jitter(Abs)",
            "MDVP:RAP","MDVP:PPQ","Jitter:DDP","MDVP:Shimmer","MDVP:Shimmer(dB)","Shimmer:APQ3",
            "Shimmer:APQ5","MDVP:APQ","Shimmer:DDA","NHR","HNR","status",
            "RPDE","DFA","spread1","spread2","D2","PPE"]
    pd.DataFrame({
        "name": [f"p{i}" for i in range(n)],
        "MDVP:Fo(Hz)": np.random.normal(154,41,n).clip(88,260),
        "MDVP:Fhi(Hz)": np.random.normal(197,91,n).clip(102,592),
        "MDVP:Flo(Hz)": np.random.normal(116,43,n).clip(65,239),
        "MDVP:Jitter(%)": np.random.exponential(0.006,n).clip(0.001,0.033),
        "MDVP:Jitter(Abs)": np.random.exponential(0.00004,n).clip(0.000007,0.00026),
        "MDVP:RAP": np.random.exponential(0.003,n).clip(0.0007,0.021),
        "MDVP:PPQ": np.random.exponential(0.003,n).clip(0.0009,0.020),
        "Jitter:DDP": np.random.exponential(0.009,n).clip(0.002,0.063),
        "MDVP:Shimmer": np.random.exponential(0.030,n).clip(0.009,0.119),
        "MDVP:Shimmer(dB)": np.random.exponential(0.28,n).clip(0.085,1.302),
        "Shimmer:APQ3": np.random.exponential(0.016,n).clip(0.004,0.056),
        "Shimmer:APQ5": np.random.exponential(0.018,n).clip(0.005,0.079),
        "MDVP:APQ": np.random.exponential(0.024,n).clip(0.007,0.138),
        "Shimmer:DDA": np.random.exponential(0.047,n).clip(0.013,0.169),
        "NHR": np.random.exponential(0.025,n).clip(0.0006,0.315),
        "HNR": np.random.normal(21.9,4.3,n).clip(8.4,33.0),
        "status": s,
        "RPDE": np.random.normal(0.499,0.103,n).clip(0.256,0.686),
        "DFA":  np.random.normal(0.718,0.055,n).clip(0.574,0.825),
        "spread1": np.random.normal(-5.68,1.09,n).clip(-7.96,-2.43),
        "spread2": np.random.normal(0.227,0.083,n).clip(0.006,0.451),
        "D2":   np.random.normal(2.38,0.38,n).clip(1.42,3.67),
        "PPE":  np.random.normal(0.207,0.090,n).clip(0.044,0.527),
    })[cols].to_csv(out, index=False)

if __name__ == "__main__":
    print("\n📦 QuantaHealth — Dataset Setup\n")
    download_pima()
    download_parkinsons()
    generate_heart()
    generate_alzheimers()
    print("\n✅ All datasets ready!\n")
