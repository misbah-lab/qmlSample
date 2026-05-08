"""
Shared inference utilities for all QuantaHealth disease models.
"""
from __future__ import annotations
import numpy as np
import joblib
import os
from pathlib import Path

MODELS_DIR = Path(__file__).parent / "saved_models"


def _load(name: str):
    p = MODELS_DIR / f"{name}.pkl"
    if not p.exists():
        raise FileNotFoundError(f"Model not found: {p}. Run: python -m ml.training.train_all")
    return joblib.load(p)


def risk_level(prob: float) -> str:
    if prob < 0.35:   return "Low"
    if prob < 0.65:   return "Moderate"
    return "High"


def shap_explanation(model, X: np.ndarray, feature_names: list, top_n: int = 5) -> list:
    try:
        import shap
        exp = shap.TreeExplainer(model)
        sv  = exp.shap_values(X)
        sv  = sv[1][0] if isinstance(sv, list) else sv[0]
        idx = np.argsort(np.abs(sv))[::-1][:top_n]
        return [{
            "feature":    feature_names[i],
            "value":      float(X[0][i]),
            "shap_value": float(sv[i]),
            "impact":     "increases risk" if sv[i] > 0 else "decreases risk",
        } for i in idx]
    except Exception:
        return []


def build_response(disease: str, model_label: str, model_name: str, prob: float,
                   prediction: int, shap: list, circuit_info: dict | None = None) -> dict:
    level = risk_level(prob)
    r = {
        "disease":          disease,
        "model_type":       model_label,
        "model_name":       model_name,
        "probability":      round(prob, 4),
        "risk_level":       level,
        "prediction":       prediction,
        "shap_explanation": shap,
    }
    if circuit_info:
        r["circuit_info"] = circuit_info
    return r


# ── Loaders ──────────────────────────────────────────────────────────────────

def load_heart_classical():
    return _load("heart_classical"), _load("heart_scaler")

def load_heart_quantum():
    return _load("heart_vqc"), _load("heart_scaler"), _load("heart_pca")

def load_diabetes_classical():
    return _load("diabetes_classical"), _load("diabetes_scaler")

def load_diabetes_quantum():
    return _load("diabetes_bqn"), _load("diabetes_scaler")

def load_alzheimers_classical():
    return _load("alzheimers_xgb"), _load("alzheimers_gbm"), _load("alzheimers_scaler")

def load_alzheimers_quantum():
    return _load("alzheimers_mvqc"), _load("alzheimers_scaler")

def load_parkinsons_classical():
    return _load("parkinsons_rf"), _load("parkinsons_scaler")

def load_parkinsons_quantum():
    return _load("parkinsons_vqc"), _load("parkinsons_scaler"), _load("parkinsons_pca")
