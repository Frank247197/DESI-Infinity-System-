import sys
from desi_resource_intelligence import __version__
from desi_resource_intelligence.healthcheck import run_healthcheck
from desi_resource_intelligence.config import Settings

if __name__ == "__main__":
    print("Python:", sys.version.split()[0])
    print("Resource centre:", __version__)
    print(run_healthcheck(Settings().manifest_path))
