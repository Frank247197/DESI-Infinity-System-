from fastapi import APIRouter
from pydantic import BaseModel
from atlas_workspace.knowledge.lecture_session_sync import LectureSessionSync

router = APIRouter(prefix="/v6.2.0/lecture", tags=["Atlas Lecture Board"])
session = LectureSessionSync()


class TeachStepRequest(BaseModel):
    prof_id: int
    content: str
    spoken_text: str
    kind: str = "equation"


class MoveBoardRequest(BaseModel):
    action: str = "scroll"
    delta_y: int = 200


@router.post("/write")
def write_to_board(req: TeachStepRequest) -> dict[str, object]:
    return session.teach_step(req.prof_id, req.content, req.spoken_text, req.kind)


@router.post("/move-board")
def move_lecture_board(req: MoveBoardRequest) -> dict[str, object]:
    return session.board.move_board(action=req.action, delta_y=req.delta_y)
