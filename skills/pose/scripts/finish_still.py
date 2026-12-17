"""Validate one TapNow still and export a white-background PNG without cropping."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

TARGET = (2496, 3312)


def export(source: Path, destination: Path) -> dict:
    if destination.suffix.lower() != ".png":
        raise ValueError("Use a new .png destination")
    with Image.open(source) as raw:
        if getattr(raw, "n_frames", 1) != 1:
            raise ValueError("Expected one still image")
        image = ImageOps.exif_transpose(raw)
        width, height = image.size
        if abs(width / height / 0.75 - 1) > 0.01:
            raise ValueError(f"Unexpected portrait ratio {width}x{height}. Check applied_params.")
        if width < 2484 or height < TARGET[1]:
            raise ValueError(f"Source {width}x{height} is too small. Check the original 4K download.")
        profile = image.info.get("icc_profile") if image.mode in ("RGB", "RGBA") else None
        if image.mode != "RGB":
            rgba = image.convert("RGBA")
            image = Image.new("RGB", rgba.size, "white")
            image.paste(rgba, mask=rgba.getchannel("A"))
        fitted = ImageOps.contain(image, TARGET, method=Image.Resampling.LANCZOS)
        dx, dy = TARGET[0] - fitted.width, TARGET[1] - fitted.height
        left, top = dx // 2, dy // 2
        canvas = Image.new("RGB", TARGET, "white")
        canvas.paste(fitted, (left, top))
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("xb") as out:
            canvas.save(out, format="PNG", icc_profile=profile)
    with Image.open(destination) as check:
        check.load()
        if check.format != "PNG" or check.size != TARGET:
            raise ValueError("PNG verification failed")
    return {"source_px": [width, height], "content_px": fitted.size,
            "padding_ltrb": [left, top, dx - left, dy - top], "output_px": TARGET}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(export(args.source, args.destination)))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
