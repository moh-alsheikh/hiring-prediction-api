# Hiring Prediction API

AI-powered REST API for predicting hiring outcomes based on candidate profiles. Built with FastAPI, containerized for production, and ready for cloud-native deployment.

---

## Features
- **Predict hiring outcome** for single or batch candidate profiles
- **Pre-trained ML model** (scikit-learn, pandas, numpy)
- **RESTful API** with OpenAPI docs (Swagger UI)
- **Input validation** and error handling
- **Rate limiting** and CORS/host security
- **Health check endpoint**
- **Logging** and monitoring (Prometheus/Grafana ready)
- **Docker & Kubernetes** deployment support
- **Extensive tests** and CI-ready

---

## Quick Start

### 1. Requirements
- Python 3.9+
- Docker (for containerized deployment)

### 2. Local Development
```bash
# Clone repo
$ git clone <repo-url>
$ cd hiring-prediction-api

# Install dependencies
$ pip install -r requirements.txt

# Run API
$ uvicorn app.main:app --reload
```

API will be available at: [http://localhost:8000/docs](http://localhost:8000/docs)

### 3. Docker Compose (Production)
```bash
$ docker-compose -f docker/docker-compose.prod.yml up --build
```

---

## API Endpoints

### Health Check
- `GET /health/` — Returns `{"status": "ok"}`

### Predict Single Candidate
- `POST /api/v1/predict`
- **Request Body:**
```json
{
  "years_experience": 5,
  "employed": "Y",
  "previous_employers": 2,
  "level_of_education": "MS",
  "top_tier_school": "N",
  "interned": "Y"
}
```
- **Response:**
```json
{
  "success": true,
  "prediction": {
    "prediction": "HIRED",
    "confidence": 0.92,
    "hiring_probability": 0.92,
    "model_type": "Logistic Regression",
    "feature_values": { ... }
  }
}
```

### Predict Batch
- `POST /api/v1/predict-batch`
- **Request Body:**
```json
{
  "candidates": [ ... ]
}
```
- **Response:**
```json
{
  "success": true,
  "predictions": [ ... ],
  "total_processed": 10
}
```

### Model Info
- `GET /api/v1/model-info`
- Returns model type, features, and metadata

---

## Configuration
- All settings can be overridden via environment variables or `.env` file (see `app/core/config.py`)
- Model/scaler/metadata files in `data/models/`

---

## Deployment
- **Docker:** See `docker/Dockerfile` and `docker/docker-compose.prod.yml`
- **Kubernetes:** See `kubernetes/` manifests
- **Monitoring:** Prometheus and Grafana configs in `monitoring/`

---

## Testing
```bash
$ pip install -r requirements-dev.txt
$ pytest --cov=app
```

---

## Contributing
1. Fork the repo & create a feature branch
2. Write tests for new features
3. Run linting/formatting: `black . && isort . && flake8 .`
4. Open a pull request

---

## License
[MIT](LICENSE)
