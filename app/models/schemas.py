from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class CandidateProfile(BaseModel):
    years_experience: int
    employed: str               # "Y" or "N"
    previous_employers: int
    level_of_education: str     # "BS", "MS", "PhD"
    top_tier_school: str        # "Y" or "N"
    interned: str               # "Y" or "N"

class PredictionResponse(BaseModel):
    success: bool
    prediction: Dict[str, Any]

class BatchRequest(BaseModel):
    candidates: List[CandidateProfile]

class PredictionResult(BaseModel):
    candidate_id: int
    status: str
    prediction: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class BatchResponse(BaseModel):
    success: bool
    predictions: List[PredictionResult]
    total_processed: int
