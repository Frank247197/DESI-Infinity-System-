class MotionDeformationEngine:
    def __init__(self, version: str = "v6.2.0"):
        self.version = version

    def compute_motion_frame(
        self,
        prof_id: int,
        pose: str = "standing",
        yaw_deg: float = 0.0,
        neck_tilt_deg: float = 0.0,
        rumple_level: float = 0.21,
    ) -> dict[str, object]:
        normalized_yaw = yaw_deg % 360.0
        neck_squeeze = round(min(1.0, abs(neck_tilt_deg) / 45.0), 3)
        fabric_fold_boost = round(min(1.0, abs(neck_tilt_deg) / 90.0) * 0.15, 3)
        return {
            "ai": "Atlas",
            "version": self.version,
            "prof_id": prof_id,
            "pose": pose,
            "yaw_deg": normalized_yaw,
            "neck_squeeze": neck_squeeze,
            "active_rumple": round(min(1.0, rumple_level + fabric_fold_boost), 3),
        }
