import pickle
import pandas as pd
import numpy as np
from typing import Dict, List, Any
import json
from pathlib import Path

from app.core.config import settings
from app.core.exceptions import ModelError, ValidationError
from app.utils.validators import validate_candidate_features

class HiringPredictor:
    """Production-ready hiring prediction class"""

    BINARY_MAP = {"Y": 1, "N": 0}
    EDU_MAP = {"BS": 0, "MS": 1, "PhD": 2}
    
    def __init__(self):
        self.model = None
        self.scaler = None
        self.feature_names = []
        self.model_type = ""
        self.metadata = {}
        self._load_model()
    
    def _load_model(self):
        """Load pre-trained model and metadata"""
        try:
            # Load model
            model_path = Path(settings.MODEL_PATH)
            if not model_path.exists() or model_path.stat().st_size == 0:                
                raise FileNotFoundError(f"Model file not found or is empty: {model_path}")
            
            with open(model_path, 'rb') as f:
                model_data = pickle.load(f)
            
            self.model = model_data['model']
            self.scaler = model_data.get('scaler')
            self.feature_names = model_data['feature_names']
            self.model_type = model_data['model_type']
            
            # Load metadata
            metadata_path = Path(settings.METADATA_PATH)
            if metadata_path.exists():
                with open(metadata_path, 'r') as f:
                    self.metadata = json.load(f)
            
        except Exception as e:
            raise ModelError(f"Failed to load model: {str(e)}")
    
    def predict_single(self, features: List[float]) -> Dict[str, Any]:
        """Predict hiring outcome for a single candidate"""
        try:
            # Validate input
            validate_candidate_features(features, self.feature_names)
            
            # Convert to DataFrame
            # feature_df = pd.DataFrame([features], columns=self.feature_names)
            feature_df = self._preprocess(features)
            
            # Apply scaling if needed
            if self.scaler and self.model_type == 'Logistic Regression':
                feature_scaled = self.scaler.transform(feature_df)
                prediction = self.model.predict(feature_scaled)[0]
                probabilities = self.model.predict_proba(feature_scaled)[0]
            else:
                prediction = self.model.predict(feature_df)[0]
                probabilities = self.model.predict_proba(feature_df)[0]
            
            return {
                'prediction': 'HIRED' if prediction == 1 else 'NOT HIRED',
                'confidence': float(probabilities.max()),
                'hiring_probability': float(probabilities[1]),
                'model_type': self.model_type,
                'feature_values': dict(zip(self.feature_names, features))
            }
            
        except ValidationError:
            raise
        except Exception as e:
            raise ModelError(f"Prediction failed: {str(e)}")
    
    def predict_batch(self, candidates: List[List[float]]) -> List[Dict[str, Any]]:
        """Predict for multiple candidates"""
        results = []
        for i, candidate in enumerate(candidates):
            try:
                result = self.predict_single(candidate)
                result['candidate_id'] = i + 1
                result['status'] = 'success'
            except Exception as e:
                result = {
                    'candidate_id': i + 1,
                    'status': 'error',
                    'error': str(e),
                    'prediction': None
                }
            results.append(result)
        return results
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get model information"""
        return {
            'model_type': self.model_type,
            'feature_names': self.feature_names,
            'feature_descriptions': {
                'Years Experience': 'Years of work experience (0-50)',
                'Previous employers': 'Number of previous employers (0-20)',
                'Level of Education': 'Education level: BS=0, MS=1, PhD=2',
                'Top-tier school': 'Top-tier school: No=0, Yes=1',
                'Interned': 'Internship experience: No=0, Yes=1'
            },
            'metadata': self.metadata
        }
    
    # def _preprocess(self, raw_features: list) -> pd.DataFrame:
    def _preprocess(self, features: Dict[str, Any]) -> pd.DataFrame:
        """Convert raw inputs (strings or numbers) into numeric DataFrame for the model."""
        # df = pd.DataFrame([raw_features], columns=self.feature_names)
        df = pd.DataFrame([features], columns=self.feature_names)

        for col in df.columns:
            if col in ["Employed?", "Top-tier school", "Interned"]:
                df[col] = df[col].map(self.BINARY_MAP)
            if col == "Level of Education":
                df[col] = df[col].map(self.EDU_MAP)

        if self.scaler:
            df = pd.DataFrame(self.scaler.transform(df), columns=df.columns)

        return df


# Global predictor instance
predictor = HiringPredictor()