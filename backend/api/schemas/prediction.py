from pydantic import BaseModel

class HeartInput(BaseModel):
    age: float; sex: float; cp: float; trestbps: float; chol: float
    fbs: float; restecg: float; thalach: float; exang: float
    oldpeak: float; slope: float; ca: float; thal: float

class DiabetesInput(BaseModel):
    Pregnancies: float; Glucose: float; BloodPressure: float
    SkinThickness: float; Insulin: float; BMI: float
    DiabetesPedigreeFunction: float; Age: float

class AlzheimersInput(BaseModel):
    Age: float; Educ: float; SES: float; MMSE: float; CDR: float
    eTIV: float; nWBV: float; ASF: float

class ParkinsonsInput(BaseModel):
    model_config = {"populate_by_name": True}
    fo:   float = None; fhi:  float = None; flo:  float = None
    jitter_pct: float = None; jitter_abs: float = None
    rap:  float = None; ppq:  float = None; ddp:  float = None
    shimmer: float = None; shimmer_db: float = None
    apq3: float = None; apq5: float = None; apq:  float = None
    dda:  float = None; nhr:  float = None; hnr:  float = None
    rpde: float = None; dfa:  float = None
    spread1: float = None; spread2: float = None
    d2:   float = None; ppe:  float = None

    # Accept raw UCI field names from the frontend
    @classmethod
    def from_raw(cls, data: dict) -> "ParkinsonsInput":
        map_ = {
            "MDVP:Fo(Hz)": "fo", "MDVP:Fhi(Hz)": "fhi", "MDVP:Flo(Hz)": "flo",
            "MDVP:Jitter(%)": "jitter_pct", "MDVP:Jitter(Abs)": "jitter_abs",
            "MDVP:RAP": "rap", "MDVP:PPQ": "ppq", "Jitter:DDP": "ddp",
            "MDVP:Shimmer": "shimmer", "MDVP:Shimmer(dB)": "shimmer_db",
            "Shimmer:APQ3": "apq3", "Shimmer:APQ5": "apq5", "MDVP:APQ": "apq",
            "Shimmer:DDA": "dda", "NHR": "nhr", "HNR": "hnr",
            "RPDE": "rpde", "DFA": "dfa", "spread1": "spread1",
            "spread2": "spread2", "D2": "d2", "PPE": "ppe",
        }
        mapped = {map_.get(k, k): v for k, v in data.items()}
        return cls(**{k: v for k, v in mapped.items() if k in cls.model_fields})

    def to_array(self):
        return [self.fo, self.fhi, self.flo, self.jitter_pct, self.jitter_abs,
                self.rap, self.ppq, self.ddp, self.shimmer, self.shimmer_db,
                self.apq3, self.apq5, self.apq, self.dda, self.nhr, self.hnr,
                self.rpde, self.dfa, self.spread1, self.spread2, self.d2, self.ppe]
