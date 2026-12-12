CAMERA_VIEWS_360 = ("front", "front_left", "left", "back_left", "back", "back_right", "right", "front_right")
NECK_JOINTS = ("neck_base", "neck_mid", "head")


def build_character_spec(
    prof_id: int,
    skin_tone: str = "#d8a47f",
    rumple_level: float = 0.21,
    texture_quality: str = "clean_hd",
) -> dict[str, object]:
    clamped_rumple = max(0.0, min(1.0, round(rumple_level, 2)))
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "prof_id": prof_id,
        "full_360_body": True,
        "supported_views": list(CAMERA_VIEWS_360),
        "neck_compression_joints": list(NECK_JOINTS),
        "skin_tone": skin_tone,
        "cloth_rumple_intensity": clamped_rumple,
        "texture_pipeline": texture_quality,
    }
