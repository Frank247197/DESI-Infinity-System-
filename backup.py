from pathlib import Path
import shutil
import zipfile

def create_catalogue_backup(catalogue_dir: str | Path, destination: str | Path) -> Path:
    source, target = Path(catalogue_dir), Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        if source.exists():
            for path in source.rglob("*"):
                if path.is_file():
                    archive.write(path, path.relative_to(source))
    return target
