from fastapi import APIRouter

router = APIRouter(prefix="/research", tags=["Research"])


@router.get("/status")
def research_status() -> dict[str, str]:
    return {"ai": "Atlas", "version": "v6.2.0", "mode": "research"}
