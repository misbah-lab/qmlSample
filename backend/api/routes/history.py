from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from db.database import get_db
from db.models import PredictionRecord

router = APIRouter()

@router.get("/")
async def get_history(limit: int = 50, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PredictionRecord).order_by(desc(PredictionRecord.created_at)).limit(limit))
    records = result.scalars().all()
    return [{"id": r.id, "disease": r.disease, "model_type": r.model_type,
             "model_name": r.model_name, "probability": r.probability,
             "risk_level": r.risk_level, "prediction": r.prediction,
             "created_at": r.created_at.isoformat() if r.created_at else None}
            for r in records]
