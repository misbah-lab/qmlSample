from sqlalchemy import Column, Integer, String, Float, DateTime, func
from db.database import Base

class PredictionRecord(Base):
    __tablename__ = "predictions"
    id         = Column(Integer, primary_key=True, index=True)
    disease    = Column(String, nullable=False)
    model_type = Column(String, nullable=False)   # Classical / Quantum
    model_name = Column(String, nullable=True)
    probability= Column(Float,  nullable=False)
    risk_level = Column(String, nullable=False)
    prediction = Column(Integer,nullable=False)
    created_at = Column(DateTime, server_default=func.now())
