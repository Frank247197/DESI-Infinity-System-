from fastapi import FastAPI
from atlas_workspace.knowledge.atlas_registry import AtlasRegistry
from lecture_board_routes import router as lecture_router

app = FastAPI(title="Atlas", version="v6.2.0")
registry = AtlasRegistry()
app.include_router(lecture_router)


@app.get("/v6.2.0/health")
def health() -> dict[str, object]:
    return {"status": "ready", **registry.status()}
