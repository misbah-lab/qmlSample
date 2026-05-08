from fastapi import APIRouter, Request, HTTPException
import numpy as np
from ml.inference import load_parkinsons_classical, load_parkinsons_quantum, shap_explanation, build_response

router = APIRouter()
FEATURES = ["MDVP:Fo(Hz)","MDVP:Fhi(Hz)","MDVP:Flo(Hz)","MDVP:Jitter(%)","MDVP:Jitter(Abs)",
            "MDVP:RAP","MDVP:PPQ","Jitter:DDP","MDVP:Shimmer","MDVP:Shimmer(dB)",
            "Shimmer:APQ3","Shimmer:APQ5","MDVP:APQ","Shimmer:DDA","NHR","HNR",
            "RPDE","DFA","spread1","spread2","D2","PPE"]
FLABELS  = ["Avg Freq","Max Freq","Min Freq","Jitter%","Jitter Abs","RAP","PPQ","DDP",
            "Shimmer","Shimmer dB","APQ3","APQ5","APQ","DDA","NHR","HNR",
            "RPDE","DFA","Spread1","Spread2","D2","PPE"]


@router.post("/predict")
async def predict_classical(request: Request):
    data = await request.json()
    try:
        model, scaler = load_parkinsons_classical()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        prob = float(model.predict_proba(Xs)[0][1])
        shap = shap_explanation(model, Xs, FLABELS)
        return build_response("Parkinson's Disease", "Classical", "Random Forest (300 trees)", prob, int(prob > 0.5), shap)
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))


@router.post("/predict/quantum")
async def predict_quantum(request: Request):
    data = await request.json()
    try:
        import pennylane as qml
        bundle, scaler, pca = load_parkinsons_quantum()
        X  = np.array([[float(data[f]) for f in FEATURES]])
        Xs = scaler.transform(X)
        Xq = pca.transform(Xs)
        w  = bundle["weights"]; nq = bundle["n_qubits"]; nl = bundle["n_layers"]
        dev = qml.device("default.qubit", wires=nq)

        @qml.qnode(dev)
        def vqc(x, wts):
            qml.AngleEmbedding(x, wires=range(nq))
            qml.StronglyEntanglingLayers(wts, wires=range(nq))
            return qml.expval(qml.PauliZ(0))

        raw  = float(vqc(Xq[0], w))
        prob = (raw + 1) / 2
        return build_response("Parkinson's Disease", "Quantum", "VQC-SPSA · Angle Embedding", prob, int(prob > 0.5), [],
                              {"n_qubits": nq, "n_layers": nl, "optimizer": "SPSA", "ansatz": "StronglyEntanglingLayers"})
    except FileNotFoundError as e: raise HTTPException(503, str(e))
    except Exception as e: raise HTTPException(500, str(e))
