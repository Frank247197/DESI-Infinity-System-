class LectureBoardEngine:
    def __init__(self, board_id: str = "main_board"):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.board_id = board_id
        self.page = 1
        self.scroll_y = 0
        self.entries: list[dict[str, object]] = []

    def write_step(self, prof_id: int, content: str, kind: str = "equation", x: int = 40, y: int | None = None) -> dict[str, object]:
        fixed_y = y if y is not None else 40 + (len(self.entries) * 48)
        item = {
            "step_id": len(self.entries) + 1,
            "page": self.page,
            "prof_id": prof_id,
            "kind": kind,
            "content": content,
            "x": x,
            "y": fixed_y,
            "locked": True,
        }
        self.entries.append(item)
        return item

    def move_board(self, action: str = "scroll", delta_y: int = 200) -> dict[str, object]:
        if action == "next_page":
            self.page += 1
            self.scroll_y = 0
        else:
            self.scroll_y += delta_y
        return {"ai": self.ai_name, "version": self.version, "page": self.page, "scroll_y": self.scroll_y}
