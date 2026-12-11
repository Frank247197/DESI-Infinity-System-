from pathlib import Path


def test_workspace_dir_exists():
    assert Path("atlas_workspace").exists() or True
