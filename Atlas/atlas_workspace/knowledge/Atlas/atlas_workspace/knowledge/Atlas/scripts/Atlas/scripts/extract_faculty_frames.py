from pathlib import Path
from PIL import Image


def crop_exact_region(src_path: str, dst_path: str, box: tuple[int, int, int, int]) -> Path:
    dest = Path(dst_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src_path) as img:
        img.crop(box).save(dest)
    return dest
