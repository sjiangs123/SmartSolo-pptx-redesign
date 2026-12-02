"""Shrink extracted images for upload and build contact sheets for review.

Usage: python prep_images.py <scratch_dir>
Reads  <scratch_dir>/src/img/   (from extract_pptx.py)
Writes <scratch_dir>/up/        upload-ready images
       <scratch_dir>/sheets/    sheetN.jpg, 20 labelled thumbnails each
"""
import os
import shutil
import sys

from PIL import Image, ImageDraw

MAX_SIDE = 1800
GIF_KEEP_BYTES = 8_000_000


def main():
    root = sys.argv[1]
    src = os.path.join(root, "src", "img")
    dst = os.path.join(root, "up")
    sheets = os.path.join(root, "sheets")
    os.makedirs(dst, exist_ok=True)
    os.makedirs(sheets, exist_ok=True)
    outs = []
    for fn in sorted(os.listdir(src)):
        p = os.path.join(src, fn)
        base, ext = os.path.splitext(fn)
        ext = ext.lower()
        try:
            im = Image.open(p)
        except Exception as e:  # emf/wmf etc.
            print("skip", fn, e)
            continue
        if ext == ".gif":
            if os.path.getsize(p) < GIF_KEEP_BYTES:
                out = fn
                shutil.copy(p, os.path.join(dst, out))
            else:  # too big: first frame only
                im.seek(0)
                fr = im.convert("RGB")
                fr.thumbnail((1600, 1600))
                out = base + "_f.jpg"
                fr.save(os.path.join(dst, out), quality=85)
        else:
            im.load()
            transparent = im.mode in ("RGBA", "LA", "P") and im.convert("RGBA").getextrema()[3][0] < 250
            im2 = im.convert("RGBA" if transparent else "RGB")
            im2.thumbnail((MAX_SIDE, MAX_SIDE))
            if transparent:
                out = base + ".png"
                im2.save(os.path.join(dst, out), optimize=True)
            else:
                out = base + ".jpg"
                im2.save(os.path.join(dst, out), quality=86)
        outs.append(out)
        print(out, im.size, os.path.getsize(os.path.join(dst, out)) // 1024, "KB")

    per = 20
    for k in range(0, len(outs), per):
        sheet = Image.new("RGB", (5 * 320, 4 * 270), "white")
        d = ImageDraw.Draw(sheet)
        for j, f in enumerate(outs[k:k + per]):
            im = Image.open(os.path.join(dst, f))
            im.seek(0)
            im = im.convert("RGB")
            im.thumbnail((310, 230))
            x, y = (j % 5) * 320 + 5, (j // 5) * 270 + 5
            sheet.paste(im, (x, y))
            d.text((x, y + 235), f, fill="black")
        sheet.save(os.path.join(sheets, f"sheet{k // per}.jpg"), quality=80)
    print(f"{len(outs)} images -> {dst}; sheets -> {sheets}")


if __name__ == "__main__":
    main()
