import os


def test_env_key_isolation():
    assert "ATLAS_SECRET_KEY" not in os.environ
