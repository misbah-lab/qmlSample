from __future__ import annotations
import numpy as np, pandas as pd, joblib, warnings
warnings.filterwarnings("ignore")
from pathlib import Path
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.decomposition import PCA
from xgboost import XGBClassifier

BASE=Path(__file__).parent.parent
MODELS=BASE/"saved_models"; MODELS.mkdir(exist_ok=True)
DATA  =BASE/"datasets"/"alzheimers.csv"
FEATS =["Age","Educ","SES","MMSE","CDR","eTIV","nWBV","ASF"]

def main():
    df=pd.read_csv(DATA)
    if "Group" in df.columns and df["Group"].dtype==object:
        df["Group"]=(df["Group"].str.strip().str.lower()!="nondemented").astype(int)
    df=df[FEATS+["Group"]].dropna()
    X=df[FEATS].values.astype(float); y=df["Group"].values.astype(int)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
    sc=StandardScaler(); Xtr=sc.fit_transform(Xtr); Xte=sc.transform(Xte)
    joblib.dump(sc, MODELS/"alzheimers_scaler.pkl")

    print("  [Alzheimer's] Training XGBoost + GBM...")
    xgb=XGBClassifier(n_estimators=200,max_depth=4,learning_rate=0.05,use_label_encoder=False,eval_metric="logloss",random_state=42)
    gbm=GradientBoostingClassifier(n_estimators=150,max_depth=3,random_state=42)
    xgb.fit(Xtr,ytr); gbm.fit(Xtr,ytr)
    avg=(xgb.predict_proba(Xte)[:,1]+gbm.predict_proba(Xte)[:,1])/2
    auc=roc_auc_score(yte,avg)
    print(f"  [Alzheimer's] Classical AUC={auc:.4f}")
    print(classification_report(yte,(avg>0.5).astype(int),zero_division=0))
    joblib.dump(xgb, MODELS/"alzheimers_xgb.pkl")
    joblib.dump(gbm, MODELS/"alzheimers_gbm.pkl")

    try:
        import pennylane as qml
        print("  [Alzheimer's] Training MVQC (Amplitude Encoding)...")
        N=4; STATE=2**N
        pca=PCA(n_components=STATE,random_state=42)
        Xtrq=pca.fit_transform(Xtr); Xteq=pca.transform(Xte)
        dev=qml.device("default.qubit",wires=N)
        @qml.qnode(dev)
        def mvqc(sv,t,p):
            qml.AmplitudeEmbedding(sv,wires=range(N),normalize=True)
            for i in range(N): qml.RY(t[i],wires=i)
            for i in range(N-1): qml.CZ(wires=[i,i+1])
            for i in range(N): qml.RZ(p[i],wires=i)
            return qml.expval(qml.PauliZ(0))
        from scipy.optimize import minimize
        p0=np.concatenate([np.random.uniform(-np.pi,np.pi,N),np.random.uniform(-np.pi,np.pi,N)])
        def cost(p):
            t,ph=p[:N],p[N:]
            pr=np.array([mvqc(Xtrq[i],t,ph) for i in range(len(Xtrq))])
            return np.mean((pr-np.where(ytr==1,1.,-1.))**2)
        res=minimize(cost,p0,method="COBYLA",options={"maxiter":120})
        ot,op=res.x[:N],res.x[N:]
        raw=np.array([mvqc(Xteq[i],ot,op) for i in range(len(Xteq))])
        auc2=roc_auc_score(yte,(raw+1)/2)
        print(f"  [Alzheimer's] MVQC AUC={auc2:.4f}")
        joblib.dump({"theta":ot,"phi":op,"n_qubits":N,"pca":pca}, MODELS/"alzheimers_mvqc.pkl")
    except ImportError: print("  [Alzheimer's] PennyLane not found — skipping quantum")

if __name__=="__main__": main()
