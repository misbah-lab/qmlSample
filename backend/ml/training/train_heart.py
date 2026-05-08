from __future__ import annotations
import numpy as np, pandas as pd, joblib, warnings
warnings.filterwarnings("ignore")
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.decomposition import PCA
from xgboost import XGBClassifier

BASE = Path(__file__).parent.parent
MODELS = BASE / "saved_models"; MODELS.mkdir(exist_ok=True)
DATA   = BASE / "datasets" / "heart.csv"
FEATS  = ["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]

def main():
    df = pd.read_csv(DATA)
    tc = "num" if "num" in df.columns else "target"
    df[tc] = (df[tc].astype(float) > 0).astype(int)
    df = df.dropna()
    X = df[FEATS].values.astype(float); y = df[tc].values.astype(int)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    sc = StandardScaler(); Xtr = sc.fit_transform(Xtr); Xte = sc.transform(Xte)
    joblib.dump(sc, MODELS/"heart_scaler.pkl")

    print("  [Heart] Training XGBoost + RF ensemble...")
    xgb = XGBClassifier(n_estimators=200,max_depth=4,learning_rate=0.05,use_label_encoder=False,eval_metric="logloss",random_state=42)
    rf  = RandomForestClassifier(n_estimators=200,max_depth=6,random_state=42)
    ens = VotingClassifier([("xgb",xgb),("rf",rf)],voting="soft")
    ens.fit(Xtr,ytr)
    auc = roc_auc_score(yte, ens.predict_proba(Xte)[:,1])
    print(f"  [Heart] Classical AUC={auc:.4f}")
    print(classification_report(yte, ens.predict(Xte), zero_division=0))
    joblib.dump(ens, MODELS/"heart_classical.pkl")

    try:
        import pennylane as qml
        print("  [Heart] Training VQC (ZZFeatureMap, PennyLane)...")
        N=4; pca=PCA(n_components=N,random_state=42)
        Xtrq=pca.fit_transform(Xtr); Xteq=pca.transform(Xte)
        joblib.dump(pca, MODELS/"heart_pca.pkl")
        dev=qml.device("default.qubit",wires=N)
        wshape=qml.StronglyEntanglingLayers.shape(n_layers=3,n_wires=N)
        @qml.qnode(dev)
        def circuit(x,w):
            qml.AngleEmbedding(x,wires=range(N),rotation="Z")
            for i in range(N):
                for j in range(i+1,N): qml.CNOT(wires=[i,j]); qml.RZ(x[i]*x[j],wires=j); qml.CNOT(wires=[i,j])
            qml.StronglyEntanglingLayers(w,wires=range(N))
            return qml.expval(qml.PauliZ(0))
        from scipy.optimize import minimize
        w0=np.random.randn(*wshape)*0.1
        def cost(w):
            p=np.array([circuit(Xtrq[i],w.reshape(wshape)) for i in range(len(Xtrq))])
            return np.mean((p-np.where(ytr==1,1.,-1.))**2)
        res=minimize(cost,w0.flatten(),method="COBYLA",options={"maxiter":80})
        ow=res.x.reshape(wshape)
        raw=np.array([circuit(Xteq[i],ow) for i in range(len(Xteq))])
        auc2=roc_auc_score(yte,(raw+1)/2)
        print(f"  [Heart] Quantum VQC AUC={auc2:.4f}")
        joblib.dump({"weights":ow,"n_qubits":N,"n_layers":3}, MODELS/"heart_vqc.pkl")
    except ImportError: print("  [Heart] PennyLane not found — skipping quantum")

if __name__=="__main__": main()
