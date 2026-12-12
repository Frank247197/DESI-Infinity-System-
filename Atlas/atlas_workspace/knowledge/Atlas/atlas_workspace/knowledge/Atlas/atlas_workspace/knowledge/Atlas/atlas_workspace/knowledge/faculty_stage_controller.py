from atlas_workspace.knowledge.faculty_motion_rig import FacultyMotionRig
from atlas_workspace.knowledge.faculty_wardrobe import FacultyWardrobe
from atlas_workspace.knowledge.multilingual_faculty_voice import resolve_multilingual_voice


class FacultyStageController:
    def __init__(self):
        self.version = "v6.2.0"
        self.wardrobe = FacultyWardrobe()
        self.rig = FacultyMotionRig()

    def render_session_state(
        self,
        prof_id: int,
        category: str = "academic",
        outfit_index: int = 0,
        pose: str = "standing",
        language_code: str = "en",
        speaking: bool = True,
    ) -> dict[str, object]:
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "face_lock": f"assets/faculty/prof_{prof_id:02d}.png",
            "wardrobe": self.wardrobe.get_outfit(prof_id, category=category, outfit_index=outfit_index),
            "motion": self.rig.build_frame_state(prof_id, pose=pose, speaking=speaking),
            "voice": resolve_multilingual_voice(prof_id, language_code=language_code),
        }
