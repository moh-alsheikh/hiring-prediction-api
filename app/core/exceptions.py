# app/core/exceptions.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.logging import logger

class ModelError(Exception):
    pass

class ValidationError(Exception):
    pass

def setup_exception_handlers(app: FastAPI):
    @app.exception_handler(ModelError)
    async def model_error_handler(request: Request, exc: ModelError):
        logger.error(f"ModelError: {exc}")
        return JSONResponse(status_code=500, content={"detail": str(exc)})

    @app.exception_handler(ValidationError)
    async def validation_error_handler(request: Request, exc: ValidationError):
        logger.warning(f"ValidationError: {exc}")
        return JSONResponse(status_code=400, content={"detail": str(exc)})
