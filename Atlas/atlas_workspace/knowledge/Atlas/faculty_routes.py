from fastapi import APIRouter, HTTPException
from atlas_workspace.knowledge.faculty_registry import FacultyRegistry

router = APIRouter(prefix="/v6.2.0/faculty", tags=["Atlas Faculty"])
registry = FacultyRegistry()


@router.get("")
def list_faculty() -> dict:
    return {"ai": "Atlas", "version": "v6.2.0", "faculty": registry.all_faculty()}


@router.get("/{prof_id}")
def get_faculty_member(prof_id: int) -> dict:
    member = registry.get_by_id(prof_id)
    if not member:
        raise HTTPException(status_code=404, detail="Faculty member not found")
    return {"ai": "Atlas", "version": "v6.2.0", "professor": member}
