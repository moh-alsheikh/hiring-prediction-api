.PHONY: help install train test lint format run docker-build docker-run clean

help:
	@echo "Available commands:"
	@echo "  install     - Install dependencies"
	@echo "  train       - Train the ML model"
	@echo "  test        - Run tests"
	@echo "  lint        - Run code linting"
	@echo "  format      - Format code"
	@echo "  run         - Run development server"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-run  - Run Docker container"
	@echo "  clean       - Clean temporary files"

install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

train:
	python scripts/train_model.py

test:
	pytest tests/ -v --cov=app

lint:
	flake8 app tests
	mypy app

format:
	black app tests scripts
	isort app tests scripts

run:
	python -m app.main

docker-build:
	docker build -f docker/Dockerfile -t hiring-prediction-api .

docker-run:
	docker-compose -f docker/docker-compose.yml up

clean:
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov