from atlas_workspace.knowledge.faculty_3d_spec import build_character_spec
from atlas_workspace.knowledge.motion_deformation_engine import MotionDeformationEngine


def test_default_21_percent_rumple_and_360_views():
    spec = build_character_spec(prof_id=1)
    assert spec["cloth_rumple_intensity"] == 0.21
    assert "back" in spec["supported_views"]
    frame = MotionDeformationEngine().compute_motion_frame(prof_id=1, pose="walking", yaw_deg=180.0, neck_tilt_deg=15.0)
    assert frame["yaw_deg"] == 180.0
    assert frame["neck_squeeze"] > 0.0
