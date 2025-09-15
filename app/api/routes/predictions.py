from fastapi import APIRouter, HTTPException, Depends
from typing import List

from app.models.schemas import (
    CandidateProfile, 
    PredictionResponse, 
    BatchRequest,
    BatchResponse
)
from app.models.predictor import predictor
from app.api.dependencies import rate_limit
from app.core.logging import logger


router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
async def predict_single(
    candidate: CandidateProfile,
    _: None = Depends(rate_limit)
):
    """Predict hiring outcome for a single candidate"""
    try:
        features = {
            "Years Experience": candidate.years_experience,
            "Employed?": candidate.employed,
            "Previous employers": candidate.previous_employers,
            "Level of Education": candidate.level_of_education,
            "Top-tier school": candidate.top_tier_school,
            "Interned": candidate.interned
        }

        
        result = predictor.predict_single(features)
        
        logger.info(f"Prediction made: {result['prediction']}")
        
        return PredictionResponse(
            success=True,
            prediction=result
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/predict-batch", response_model=BatchResponse)
async def predict_batch(
    request: BatchRequest,
    _: None = Depends(rate_limit)
):
    """Predict for multiple candidates"""
    if len(request.candidates) > 100:
        raise HTTPException(
            status_code=400, 
            detail="Maximum 100 candidates per batch"
        )
    
    try:
        candidates_data = []
        for candidate in request.candidates:
            candidates_data.append([
                candidate.years_experience,
                candidate.previous_employers,
                candidate.level_of_education,
                candidate.top_tier_school,
                candidate.interned
            ])
        
        results = predictor.predict_batch(candidates_data)
        
        return BatchResponse(
            success=True,
            predictions=results,
            total_processed=len(results)
        )
        
    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/model-info")
async def get_model_info():
    """Get information about the loaded model"""
    return predictor.get_model_info()