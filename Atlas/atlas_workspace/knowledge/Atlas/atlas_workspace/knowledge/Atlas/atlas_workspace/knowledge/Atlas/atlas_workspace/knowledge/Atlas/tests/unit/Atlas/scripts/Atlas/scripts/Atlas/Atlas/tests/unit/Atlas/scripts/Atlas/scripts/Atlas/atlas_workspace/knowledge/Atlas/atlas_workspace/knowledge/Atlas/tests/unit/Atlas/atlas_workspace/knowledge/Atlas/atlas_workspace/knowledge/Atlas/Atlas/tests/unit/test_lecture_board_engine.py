from atlas_workspace.knowledge.lecture_session_sync import LectureSessionSync


def test_equations_persist_without_shifting():
    sync = LectureSessionSync()
    s1 = sync.teach_step(1, "E = mc^2", "First, energy equals mass times the speed of light squared.")
    s2 = sync.teach_step(1, "F = ma", "Next, force equals mass times acceleration.")
    assert s1["board_entry"]["y"] == 40
    assert s2["board_entry"]["y"] == 88
    assert len(s2["board_snapshot"]) == 2
    assert s2["board_snapshot"][0]["content"] == "E = mc^2"
