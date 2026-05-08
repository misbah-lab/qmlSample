from fastapi import APIRouter, Request
import numpy as np
from ml.inference import (load_heart_classical, load_heart_quantum,
                           shap_explanation, build_response, risk_level)

router = APIRouter()
FEATURES = ["age","sex","cp","trestbps","chol","fbs","restecg",
            "thalach","exang","oldpeak","slope","ca","thal"]
FLABELS  = ["Age","Sex","Chest Pain","Resting BP","Cholesterol","Fasting BS",
            "Resting ECG","Max HR","Exercise Angina","ST Depression","ST Slope","Vessels","Thal"]


@router.post("/predict")
async def predict_classical(request: Request):
    data = await request.json()
    try:
        model, scaler = load_heart_classical()
        X = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        prob = float(model.predict_proba(Xs)[0][1])
        base = model.estimators_[0] if hasattr(model, "estimators_") else model
        shap = shap_explanation(base, Xs, FLABELS)
        return build_response("Heart Disease", "Classical", "XGBoost + RF Ensemble", prob, int(prob > 0.5), shap)
    except FileNotFoundError as e:
        from fastapi import HTTPException; raise HTTPException(503, str(e))
    except Exception as e:
        from fastapi import HTTPException; raise HTTPException(500, str(e))


@router.post("/predict/quantum")
async def predict_quantum(request: Request):
    data = await request.json()
    try:
        import pennylane as qml
        bundle, scaler, pca = load_heart_quantum()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        Xq = pca.transform(Xs)
        w  = bundle["weights"]; nq = bundle["n_qubits"]; nl = bundle["n_layers"]
        dev = qml.device("default.qubit", wires=nq)

        @qml.qnode(dev)
        def circuit(inp, wts):
            qml.AngleEmbedding(inp, wires=range(nq), rotation="Z")
            for i in range(nq):
                for j in range(i+1, nq):
                    qml.CNOT(wires=[i,j]); qml.RZ(inp[i]*inp[j], wires=j); qml.CNOT(wires=[i,j])
            qml.StronglyEntanglingLayers(wts, wires=range(nq))
            return qml.expval(qml.PauliZ(0))

        raw  = float(circuit(Xq[0], w))
        prob = (raw + 1) / 2
        return build_response("Heart Disease", "Quantum", "VQC · ZZFeatureMap", prob, int(prob > 0.5), [],
                              {"n_qubits": nq, "n_layers": nl, "feature_map": "ZZFeatureMap", "ansatz": "StronglyEntanglingLayers"})
    except FileNotFoundError as e:
        from fastapi import HTTPException; raise HTTPException(503, str(e))
    except Exception as e:
        from fastapi import HTTPException; raise HTTPException(500, str(e))
