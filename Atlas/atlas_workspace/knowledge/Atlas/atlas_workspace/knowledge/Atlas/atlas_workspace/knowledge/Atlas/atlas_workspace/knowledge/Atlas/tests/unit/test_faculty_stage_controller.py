from atlas_workspace.knowledge.faculty_stage_controller import FacultyStageController


def test_full_body_multilingual_outfit_state():
    ctrl = FacultyStageController()
    state = ctrl.render_session_state(
        prof_id=11,
        category="medical",
        outfit_index=1,
        pose="walking",
        language_code="fr",
        speaking=True,
    )
    assert state["version"] == "v6.2.0"
    assert state["motion"]["framing"] == "full_body"
    assert state["motion"]["pose"] == "walking"
    assert state["wardrobe"]["outfit"] == "white_lab_coat"
    assert state["voice"]["language"] == "fr"
