from fastapi import APIRouter
from pydantic import BaseModel
from wiring_pipeline import AtlasWiringPipeline

router = APIRouter(prefix="/v6.2.0/wire", tags=["Atlas Wiring"])
pipeline = AtlasWiringPipeline()


class WireRunRequest(BaseModel):
    prompt: str
    domain: str = "scientific_knowledge"
    tier: str = "experimental"
    allow_experimental: bool = True


@router.post("/run")
def run_wired_task(req: WireRunRequest) -> dict[str, object]:
    return pipeline.run_task(
        prompt=req.prompt,
        domain=req.domain,
        tier=req.tier,
        allow_experimental=req.allow_experimental,
    )
