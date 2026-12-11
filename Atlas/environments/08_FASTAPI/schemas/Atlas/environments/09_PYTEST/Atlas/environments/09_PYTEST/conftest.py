import pytest


@pytest.fixture
def atlas_meta() -> dict[str, str]:
    return {"ai": "Atlas", "version": "v6.2.0"}
