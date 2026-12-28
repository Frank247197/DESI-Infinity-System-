from ..config import Settings

def get_settings() -> Settings:
    """Returns application settings (paths, limits, network flags)."""
    return Settings()
