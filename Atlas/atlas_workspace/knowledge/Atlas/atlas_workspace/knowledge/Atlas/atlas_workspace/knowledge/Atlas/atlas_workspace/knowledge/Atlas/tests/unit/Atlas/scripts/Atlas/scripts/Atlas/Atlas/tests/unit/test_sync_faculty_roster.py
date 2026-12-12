from pathlib import Path
import json
from scripts.sync_faculty_roster import sync_portraits


def test_sync_updates_portrait_paths(tmp_path):
    img_dir = tmp_path / "portraits"
    img_dir.mkdir()
    (img_dir / "prof_01.png").write_bytes(b"fake")
    roster = tmp_path / "roster.json"
    roster.write_text(json.dumps({"professors": [{"id": 1, "name": "Prof One"}]}), encoding="utf-8")
    res = sync_portraits(str(roster), str(img_dir))
    assert res["updated"] == 1
    assert Path(roster).read_text(encoding="utf-8")
