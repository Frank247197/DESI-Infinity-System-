VALID_POSES = ("standing", "sitting", "walking", "lecturing", "demonstrating")
BODY_PARTS = ("head", "face_lipsync", "neck", "torso", "left_arm", "right_arm", "hands", "legs")


class FacultyMotionRig:
    def __init__(self):
        self.version = "v6.2.0"

    def build_frame_state(self, prof_id: int, pose: str = "standing", speaking: bool = False) -> dict[str, object]:
        if pose not in VALID_POSES:
            raise ValueError(f"Unsupported pose: {pose}")
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "framing": "full_body",
            "pose": pose,
            "speaking": speaking,
            "active_joints": list(BODY_PARTS),
        }
