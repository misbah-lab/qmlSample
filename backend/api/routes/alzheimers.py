from fastapi import APIRouter, Request, HTTPException
import numpy as np
from ml.inference import load_alzheimers_classical, load_alzheimers_quantum, shap_explanation, build_response

router = APIRouter()
FEATURES = ["Age","Educ","SES","MMSE","CDR","eTIV","nWBV","ASF"]
FLABELS  = ["Age","Education","Socioeconomic","MMSE","CDR","eTIV","Brain Vol","ASF"]


@router.post("/predict")
async def predict_classical(request: Request):
    data = await request.json()
    try:
        xgb, gbm, scaler = load_alzheimers_classical()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        p1 = float(xgb.predict_proba(Xs)[0][1])
        p2 = float(gbm.predict_proba(Xs)[0][1])
        prob = (p1 + p2) / 2
        shap = shap_explanation(xgb, Xs, FLABELS)
        return build_response("Alzheimer's Disease", "Classical", "XGBoost + GBM Ensemble", prob, int(prob > 0.5), shap)
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))


@router.post("/predict/quantum")
async def predict_quantum(request: Request):
    data = await request.json()
    try:
        import pennylane as qml
        bundle, scaler = load_alzheimers_quantum()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        pca = bundle["pca"]; theta = bundle["theta"]; phi = bundle["phi"]; nq = bundle["n_qubits"]
        Xq = pca.transform(Xs)
        dev = qml.device("default.qubit", wires=nq)

        @qml.qnode(dev)
        def mvqc(sv, t, p):
            qml.AmplitudeEmbedding(sv, wires=range(nq), normalize=True)
            for i in range(nq): qml.RY(t[i], wires=i)
            for i in range(nq-1): qml.CZ(wires=[i, i+1])
            for i in range(nq): qml.RZ(p[i], wires=i)
            return qml.expval(qml.PauliZ(0))

        raw  = float(mvqc(Xq[0], theta, phi))
        prob = (raw + 1) / 2
        return build_response("Alzheimer's Disease", "Quantum", "MVQC · Amplitude Encoding", prob, int(prob > 0.5), [],
                              {"n_qubits": nq, "ansatz": "RY-CZ-RZ", "encoding": "Amplitude", "paper": "Samsudeen et al. 2025"})
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))
