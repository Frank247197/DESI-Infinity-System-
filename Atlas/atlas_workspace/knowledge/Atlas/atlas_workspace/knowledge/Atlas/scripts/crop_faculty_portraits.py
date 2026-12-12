from pathlib import Path
from PIL import Image


def crop_grid_tiles(image_path: str, out_dir: str, rows: int, cols: int, prefix: str) -> None:
    img = Image.open(image_path)
    w, h = img.size
    tile_w, tile_h = w / cols, h / rows
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    idx = 1
    for r in range(rows):
        for c in range(cols):
            box = (int(c * tile_w), int(r * tile_h), int((c + 1) * tile_w), int((r + 1) * tile_h))
            img.crop(box).save(dest / f"{prefix}_{idx:02d}.png")
            idx += 1
