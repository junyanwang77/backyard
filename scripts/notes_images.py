"""Build responsive WebP siblings while preserving the original reading assets."""

from html import escape
from pathlib import Path
import subprocess

PHOTO_EXTENSIONS = {".jpg", ".jpeg", ".png"}
# Match .page-width gutters and the 44rem article column.
SIZES = "min(44rem, calc(100vw - 2 * clamp(1rem, 5vw, 4rem)))"
TARGET_BYTES = 150_000


def encode_webp(original, width, original_width):
    for quality in (88, 84, 80):
        command = ["cwebp", "-quiet", "-q", str(quality), "-m", "6",
                   "-sharp_yuv", "-metadata", "icc"]
        if width < original_width:
            command += ["-resize", str(width), "0", "-resize_mode", "down_only"]
        try:
            result = subprocess.run(
                command + [str(original.resolve()), "-o", "-"],
                check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
        except FileNotFoundError as error:
            raise ValueError("生成成长手记照片需要本地 cwebp 编码工具") from error
        except subprocess.CalledProcessError as error:
            raise ValueError(f"无法生成 {original.name} 的 WebP：{error.stderr.decode(errors='replace').strip()}") from error
        if len(result.stdout) <= TARGET_BYTES:
            break
    return result.stdout


class NoteImages:
    def __init__(self, source, site, dimensions, loading):
        if loading not in ("lazy", "eager", "first-eager"):
            raise ValueError("image_loading 须为 lazy、eager 或 first-eager")
        self.source = source
        self.site = site
        self.dimensions = dimensions
        self.loading = loading
        self.assets = {}
        self.first_image = True

    def markup(self, filename, alt):
        size = self.dimensions[filename]
        if len(size) != 2 or any(type(value) is not int or value <= 0 for value in size):
            raise ValueError(f"图片尺寸无效：{filename}")
        width, height = size
        draft = self.source / filename
        public = self.site / filename
        original = draft if draft.is_file() else public
        if not original.is_file():
            raise ValueError(f"缺少图片：{filename}")
        path = f"images/{filename}"
        if original.resolve() != public.resolve():
            self.assets[path] = original.read_bytes()

        eager = self.loading == "eager" or (self.loading == "first-eager" and self.first_image)
        self.first_image = False
        loading = "eager" if eager else "lazy"
        priority = ' fetchpriority="low"' if eager else ""
        img = (f'<img src="{path}" alt="{escape(alt)}" width="{width}" height="{height}" '
               f'loading="{loading}" decoding="async"{priority}>')
        if Path(filename).suffix not in PHOTO_EXTENSIONS:
            return img

        widths = sorted({min(width, 640), min(width, 1080)})
        candidates = []
        for candidate in widths:
            asset = f"images/optimized/{filename}/{candidate}.webp"
            if asset not in self.assets:
                self.assets[asset] = encode_webp(original, candidate, width)
            candidates.append(f"{asset} {candidate}w")
        srcset = ", ".join(candidates)
        return f'<picture><source type="image/webp" srcset="{srcset}" sizes="{SIZES}">{img}</picture>'
