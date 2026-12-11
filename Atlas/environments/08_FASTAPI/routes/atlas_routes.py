from fastapi import APIRouter

router = APIRouter(prefix="/atlas", tags=["Atlas"])


@router.get("/info")
def atlas_info() -> dict[str, str]:
    return {"ai": "Atlas", "version": "v6.2.0"}
