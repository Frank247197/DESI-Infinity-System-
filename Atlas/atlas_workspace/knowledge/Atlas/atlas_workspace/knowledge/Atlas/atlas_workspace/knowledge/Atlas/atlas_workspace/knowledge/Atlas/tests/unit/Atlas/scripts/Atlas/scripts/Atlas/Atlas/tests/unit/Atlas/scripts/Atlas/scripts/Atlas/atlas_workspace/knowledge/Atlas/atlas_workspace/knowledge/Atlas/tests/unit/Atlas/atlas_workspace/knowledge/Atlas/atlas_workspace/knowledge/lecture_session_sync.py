from atlas_workspace.knowledge.lecture_board_engine import LectureBoardEngine


class LectureSessionSync:
    def __init__(self):
        self.version = "v6.2.0"
        self.board = LectureBoardEngine()

    def teach_step(self, prof_id: int, equation_or_note: str, spoken_text: str, kind: str = "equation") -> dict[str, object]:
        entry = self.board.write_step(prof_id=prof_id, content=equation_or_note, kind=kind)
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "board_entry": entry,
            "professor_target": {"x": entry["x"], "y": entry["y"], "gesture": "write_and_point"},
            "speech": spoken_text,
            "board_snapshot": list(self.board.entries),
        }
