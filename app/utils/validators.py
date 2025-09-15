# Input validation
# app/utils/validators.py

from typing import Dict, Any
from app.core.exceptions import ValidationError


def validate_candidate_features(features: Dict[str, Any], required_fields: list[str]) -> Dict[str, Any]:
    """
    Validate that all required fields exist and are not None.

    Args:
        features (dict): Candidate feature data.
        required_fields (list[str]): Expected feature names.

    Returns:
        dict: Validated and cleaned features.

    Raises:
        ValidationError: If any required field is missing or None.
    """
    missing = [f for f in required_fields if f not in features or features[f] is None]
    if missing:
        raise ValidationError(f"Missing required features: {', '.join(missing)}")

    return features
