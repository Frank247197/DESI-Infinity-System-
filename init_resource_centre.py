from desi_resource_intelligence.config import Settings
from desi_resource_intelligence.registry import ResourceRegistry

if __name__ == "__main__":
    registry = ResourceRegistry(Settings().manifest_path)
    print(f"DESI∞ resource catalogue initialized at {registry.path}")
