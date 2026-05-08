# QuantaHealth — Datasets

The setup script auto-generates synthetic datasets matching real-world distributions.
For best model accuracy, replace them with the official datasets below.

---

## 1. Heart Disease — UCI Cleveland
- **Source**: https://archive.ics.uci.edu/dataset/45/heart+disease
- **File**: `heart.csv`
- **Columns needed**: age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, num
- **Note**: Set `num` values: 0=no disease, 1–4=disease (script normalises to binary)

## 2. Diabetes — PIMA Indians
- **Source**: https://www.kaggle.com/uciml/pima-indians-diabetes-database
- **File**: `diabetes.csv`  ← auto-downloaded by `download_datasets.py`
- **Columns**: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age, Outcome

## 3. Alzheimer's — OASIS MRI
- **Source**: https://www.oasis-brains.org/ (free registration)
- **File**: `alzheimers.csv`
- **Columns**: Age, Educ, SES, MMSE, CDR, eTIV, nWBV, ASF, Group
- **Note**: Group column: "Nondemented"=0, "Demented"=1 (or use 0/1 directly)

## 4. Parkinson's — UCI Speech
- **Source**: https://archive.ics.uci.edu/ml/datasets/parkinsons
- **File**: `parkinsons.csv`  ← auto-downloaded by `download_datasets.py`
- **Columns**: 22 vocal features + status (0=healthy, 1=Parkinson's)

---

## Synthetic Fallback

If any download fails, the setup script generates statistically realistic synthetic
data matching the original distributions. These synthetic datasets produce working
models for demonstration, but real datasets will yield higher accuracy.
