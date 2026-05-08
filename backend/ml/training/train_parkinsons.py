from __future__ import annotations
import numpy as np, pandas as pd, joblib, warnings
warnings.filterwarnings("ignore")
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.decomposition import PCA

BASE=Path(__file__).parent.parent
MODELS=BASE/"saved_models"; MODELS.mkdir(exist_ok=True)
DATA  =BASE/"datasets"/"parkinsons.csv"
FEATS =["MDVP:Fo(Hz)","MDVP:Fhi(Hz)","MDVP:Flo(Hz)","MDVP:Jitter(%)","MDVP:Jitter(Abs)",
        "MDVP:RAP","MDVP:PPQ","Jitter:DDP","MDVP:Shimmer","MDVP:Shimmer(dB)",
        "Shimmer:APQ3","Shimmer:APQ5","MDVP:APQ","Shimmer:DDA","NHR","HNR",
        "RPDE","DFA","spread1","spread2","D2","PPE"]

def main():
    df=pd.read_csv(DATA)
    if "name" in df.columns: df=df.drop(columns=["name"])
    X=df[FEATS].values.astype(float); y=df["status"].values.astype(int)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
    sc=StandardScaler(); Xtr=sc.fit_transform(Xtr); Xte=sc.transform(Xte)
    joblib.dump(sc, MODELS/"parkinsons_scaler.pkl")

    print("  [Parkinson's] Training Random Forest...")
    rf=RandomForestClassifier(n_estimators=300,max_depth=10,min_samples_leaf=2,random_state=42,n_jobs=-1)
    rf.fit(Xtr,ytr)
    auc=roc_auc_score(yte,rf.predict_proba(Xte)[:,1])
    print(f"  [Parkinson's] Classical AUC={auc:.4f}")
    print(classification_report(yte,rf.predict(Xte),zero_division=0))
    joblib.dump(rf, MODELS/"parkinsons_rf.pkl")

    try:
        import pennylane as qml
        print("  [Parkinson's] Training VQC-SPSA...")
        N=4; NL=2
        pca=PCA(n_components=N,random_state=42)
        Xtrq=pca.fit_transform(Xtr); Xteq=pca.transform(Xte)
        joblib.dump(pca, MODELS/"parkinsons_pca.pkl")
        dev=qml.device("default.qubit",wires=N)
        wshape=qml.StronglyEntanglingLayers.shape(n_layers=NL,n_wires=N)
        @qml.qnode(dev)
        def vqc(x,w):
            qml.AngleEmbedding(x,wires=range(N))
            qml.StronglyEntanglingLayers(w,wires=range(N))
            return qml.expval(qml.PauliZ(0))
        fw=np.random.randn(*wshape).flatten()*0.3
        a,c,A,alpha,gamma=0.15,0.1,10,0.602,0.101
        def loss(w):
            p=np.array([vqc(Xtrq[i],w.reshape(wshape)) for i in range(len(Xtrq))])
            return np.mean((p-np.where(ytr==1,1.,-1.))**2)
        for k in range(1,61):
            ak=a/(k+A)**alpha; ck=c/k**gamma
            d=np.random.choice([-1.,1.],size=len(fw))
            gh=(loss(fw+ck*d)-loss(fw-ck*d))/(2*ck*d)
            fw=fw-ak*gh
            if k%20==0: print(f"    SPSA {k}/60 loss={loss(fw):.4f}")
        ow=fw.reshape(wshape)
        raw=np.array([vqc(Xteq[i],ow) for i in range(len(Xteq))])
        auc2=roc_auc_score(yte,(raw+1)/2)
        print(f"  [Parkinson's] VQC-SPSA AUC={auc2:.4f}")
        joblib.dump({"weights":ow,"n_qubits":N,"n_layers":NL}, MODELS/"parkinsons_vqc.pkl")
    except ImportError: print("  [Parkinson's] PennyLane not found — skipping quantum")

if __name__=="__main__": main()
