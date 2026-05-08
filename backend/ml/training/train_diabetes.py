from __future__ import annotations
import numpy as np, pandas as pd, joblib, warnings
warnings.filterwarnings("ignore")
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.decomposition import PCA
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE

BASE = Path(__file__).parent.parent
MODELS = BASE/"saved_models"; MODELS.mkdir(exist_ok=True)
DATA   = BASE/"datasets"/"diabetes.csv"
FEATS  = ["Pregnancies","Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age"]

def main():
    df = pd.read_csv(DATA)
    z = ["Glucose","BloodPressure","SkinThickness","Insulin","BMI"]
    df[z] = df[z].replace(0,np.nan).fillna(df[z].median())
    X = df[FEATS].values.astype(float); y = df["Outcome"].values.astype(int)
    Xtr,Xte,ytr,yte = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
    sc = StandardScaler(); Xtr=sc.fit_transform(Xtr); Xte=sc.transform(Xte)
    joblib.dump(sc, MODELS/"diabetes_scaler.pkl")

    print("  [Diabetes] Training XGBoost + SMOTE...")
    Xr,yr = SMOTE(random_state=42).fit_resample(Xtr,ytr)
    xgb = XGBClassifier(n_estimators=300,max_depth=4,learning_rate=0.05,subsample=0.8,colsample_bytree=0.8,use_label_encoder=False,eval_metric="logloss",random_state=42)
    xgb.fit(Xr,yr)
    auc=roc_auc_score(yte,xgb.predict_proba(Xte)[:,1])
    print(f"  [Diabetes] Classical AUC={auc:.4f}")
    print(classification_report(yte,xgb.predict(Xte),zero_division=0))
    joblib.dump(xgb, MODELS/"diabetes_classical.pkl")

    try:
        import pennylane as qml
        print("  [Diabetes] Training BQN (Amplitude Encoding)...")
        N=4; pca=PCA(n_components=2**N,random_state=42)
        Xtrq=pca.fit_transform(Xtr); Xteq=pca.transform(Xte)
        def ae(x): n=np.linalg.norm(x); return x/n if n>0 else x
        dev=qml.device("default.qubit",wires=N)
        @qml.qnode(dev)
        def bqn(sv,w):
            qml.AmplitudeEmbedding(sv,wires=range(N),normalize=True)
            for i in range(N): qml.RY(w[i],wires=i)
            for i in range(N-1): qml.CNOT(wires=[i,i+1])
            return qml.expval(qml.PauliZ(0))
        from scipy.optimize import minimize
        w0=np.random.uniform(-np.pi,np.pi,N)
        def cost(w): p=np.array([bqn(ae(Xtrq[i]),w) for i in range(len(Xtrq))]); return np.mean((p-np.where(ytr==1,1.,-1.))**2)
        res=minimize(cost,w0,method="COBYLA",options={"maxiter":100})
        ow=res.x
        raw=np.array([bqn(ae(Xteq[i]),ow) for i in range(len(Xteq))])
        auc2=roc_auc_score(yte,(raw+1)/2)
        print(f"  [Diabetes] BQN AUC={auc2:.4f}")
        joblib.dump({"weights":ow,"n_qubits":N,"pca":pca}, MODELS/"diabetes_bqn.pkl")
    except ImportError: print("  [Diabetes] PennyLane not found — skipping quantum")

if __name__=="__main__": main()
