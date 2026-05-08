from pydantic_settings import BaseSettings
from typing import List
import json

class Settings(BaseSettings):
    APP_NAME: str = "QuantaHealth API"
    VERSION: str  = "1.0.0"
    DEBUG: bool   = True
    HOST: str     = "0.0.0.0"
    PORT: int     = 8000
    ALLOWED_ORIGINS: str = '["http://localhost:5173","http://localhost:3000"]'
    DATABASE_URL: str    = "sqlite+aiosqlite:///./db/quantahealth.db"
    QUANTUM_BACKEND: str = "default.qubit"
    N_QUBITS: int        = 4
    QML_MAX_ITERS: int   = 100

    @property
    def origins(self) -> List[str]:
        return json.loads(self.ALLOWED_ORIGINS)

    class Config:
        env_file = ".env"
        extra    = "ignore"

settings = Settings()
