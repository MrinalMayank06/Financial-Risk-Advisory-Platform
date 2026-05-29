from pydantic import BaseModel, Field
from typing import Any, Dict


class IngestRequest(BaseModel):
    record: Dict[str, Any] = Field(..., description="Raw Finance record")


class PredictionRequest(BaseModel):
    amount: float
    merchant_type: str
    location_type: str
    hour: float
    account_age_days: float
    transactions_last_24h: float
    previous_chargebacks: float
    portfolio_volatility: float

    model_config = {
        "json_schema_extra": {
            "example": {
            "amount": 12500.0,
        "merchant_type": "jewelry",
        "location_type": "international",
        "hour": 2,
        "account_age_days": 45,
        "transactions_last_24h": 7,
        "previous_chargebacks": 1,
        "portfolio_volatility": 0.42
            }
        }
    }


class AgentRequest(BaseModel):
    question: str = Field(..., min_length=3, description="User question for multi-agent system")
    user_role: str = "analyst"


class DocumentSearchRequest(BaseModel):
    query: str = Field(..., min_length=3)
    top_k: int = 3
