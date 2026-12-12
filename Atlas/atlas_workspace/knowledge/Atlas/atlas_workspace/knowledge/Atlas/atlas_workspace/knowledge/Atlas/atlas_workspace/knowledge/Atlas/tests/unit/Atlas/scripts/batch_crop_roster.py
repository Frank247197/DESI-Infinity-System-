from pathlib import Path
from PIL import Image


def batch_crop(src_image: str, out_dir: str, boxes: list[tuple[int, int, int, int]], prefix: str) -> list[str]:
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    saved = []
    with Image.open(src_image) as img:
        for idx, box in enumerate(boxes, start=1):
            out_file = dest / f"{prefix}_{idx:02d}.png"
            img.crop(box).save(out_file)
            saved.append(str(out_file))
    return saved
