from fastapi import FastAPI
from fastapi.responses import JSONResponse

from api.routes.evaluate import router as evaluate_router
from api.routes.extract_criteria import router as extract_criteria_router
from api.routes.health import router as health_router
from domain.errors import InputTooLongError, ModelResponseError, ProviderNotReadyError

app = FastAPI(title="GigaChat service", version="0.1.0")

app.include_router(health_router)
app.include_router(extract_criteria_router)
app.include_router(evaluate_router)


@app.exception_handler(InputTooLongError)
def handle_input_too_long(_: FastAPI, exc: InputTooLongError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.exception_handler(ModelResponseError)
def handle_model_response_error(_: FastAPI, exc: ModelResponseError) -> JSONResponse:
    return JSONResponse(status_code=502, content={"detail": str(exc)})


@app.exception_handler(ProviderNotReadyError)
def handle_provider_not_ready(_: FastAPI, exc: ModelResponseError) -> JSONResponse:
    return JSONResponse(status_code=503, content={"detail": str(exc)})
