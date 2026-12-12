from fastapi import APIRouter
from fastapi.staticfiles import StaticFiles

router = APIRouter()


def mount_faculty_media(app, directory: str = "Atlas/atlas_workspace/cache/faculty_portraits") -> None:
    app.mount("/faculty-media", StaticFiles(directory=directory), name="faculty-media")
