#!/usr/bin/env python3
"""
Model training script
Usage: python scripts/train_model.py
"""

import sys
import json
import pickle
from pathlib import Path
from datetime import datetime

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Add app to Python path
sys.path.append(str(Path(__file__).parent.parent))
from app.core.config import settings


def train_and_save_model():
    """Train model using CSV and save artifacts"""
    print("🚀 Starting model training...")

    # Load dataset
    data = pd.read_csv("data/processed/training_data.csv")

    # Map binary columns to 0/1
    binary_map = {"Y": 1, "N": 0}
    for col in ["Employed?", "Top-tier school", "Interned", "Hired"]:
        data[col] = data[col].map(binary_map)

    # Encode 'Level of Education' (BS=0, MS=1, PhD=2)
    edu_map = {"BS": 0, "MS": 1, "PhD": 2}
    data["Level of Education"] = data["Level of Education"].map(edu_map)

    # Select features and target
    feature_names = ["Years Experience", "Employed?", "Previous employers",
                     "Level of Education", "Top-tier school", "Interned"]
    X = data[feature_names]
    y = data["Hired"]

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    trained_model = RandomForestClassifier(random_state=42)
    trained_model.fit(X_train_scaled, y_train)

    # Evaluate
    preds = trained_model.predict(X_test_scaled)
    test_accuracy = accuracy_score(y_test, preds)

    # Save model artifacts
    model_data = {
        "model": trained_model,
        "scaler": scaler,
        "feature_names": feature_names,
        "model_type": "Random Forest",
    }

    Path(settings.MODEL_PATH).parent.mkdir(parents=True, exist_ok=True)

    with open(settings.MODEL_PATH, "wb") as f:
        pickle.dump(model_data, f)

    # Save metadata
    metadata = {
        "training_date": datetime.now().isoformat(),
        "accuracy": test_accuracy,
        "features_count": len(feature_names),
        "training_samples": len(X_train),
    }

    with open(settings.METADATA_PATH, "w") as f:
        json.dump(metadata, f, indent=2)

    print(f"✅ Model training completed and saved to {settings.MODEL_PATH}")
    print(f"📊 Test Accuracy: {test_accuracy:.2f}")


if __name__ == "__main__":
    train_and_save_model()
