import uvicorn

from config import load_settings

def run() -> None:
    settings = load_settings()
    uvicorn.run(
        "api.app:app",
        host=settings.ml_host,
        port=settings.ml_port,
        reload=False,
    )

if __name__ == "__main__":
    run()
