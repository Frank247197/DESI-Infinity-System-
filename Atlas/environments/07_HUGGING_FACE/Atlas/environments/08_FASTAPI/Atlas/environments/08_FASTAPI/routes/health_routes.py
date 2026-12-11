from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def atlas_health() -> dict[str, str]:
    return {"ai": "Atlas", "version": "v6.2.0", "status": "ok"}
