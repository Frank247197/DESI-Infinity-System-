from fastapi import FastAPI
from desi_master_core import AI_NAME, VERSION

app = FastAPI(title=f"{AI_NAME} API", version=VERSION)


@app.get("/health")
def health() -> dict[str, str]:
    return {"ai": AI_NAME, "version": VERSION, "status": "ok"}
