from fastapi import APIRouter, Request, HTTPException
import numpy as np
from ml.inference import load_diabetes_classical, load_diabetes_quantum, shap_explanation, build_response

router = APIRouter()
FEATURES = ["Pregnancies","Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age"]
FLABELS  = ["Pregnancies","Glucose","Blood Pressure","Skin Thickness","Insulin","BMI","Pedigree Function","Age"]


@router.post("/predict")
async def predict_classical(request: Request):
    data = await request.json()
    try:
        model, scaler = load_diabetes_classical()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        prob = float(model.predict_proba(Xs)[0][1])
        shap = shap_explanation(model, Xs, FLABELS)
        return build_response("Diabetes", "Classical", "XGBoost + SMOTE", prob, int(prob > 0.5), shap)
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))


@router.post("/predict/quantum")
async def predict_quantum(request: Request):
    data = await request.json()
    try:
        import pennylane as qml
        bundle, scaler = load_diabetes_quantum()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        pca = bundle["pca"]
        Xq  = pca.transform(Xs)
        w   = bundle["weights"]; nq = bundle["n_qubits"]

        def amp_enc(x):
            n = np.linalg.norm(x); return x / n if n > 0 else x

        dev = qml.device("default.qubit", wires=nq)
        @qml.qnode(dev)
        def bqn(sv, wts):
            qml.AmplitudeEmbedding(sv, wires=range(nq), normalize=True)
            for i in range(nq): qml.RY(wts[i], wires=i)
            for i in range(nq-1): qml.CNOT(wires=[i, i+1])
            return qml.expval(qml.PauliZ(0))

        raw  = float(bqn(amp_enc(Xq[0]), w))
        prob = (raw + 1) / 2
        return build_response("Diabetes", "Quantum", "BQN · Amplitude Encoding", prob, int(prob > 0.5), [],
                              {"n_qubits": nq, "encoding": "Amplitude", "architecture": "Binary Quantum Neuron"})
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))
