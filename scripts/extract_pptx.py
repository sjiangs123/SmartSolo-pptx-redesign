"""Dump every slide's text, images, tables and master/layout elements of a .pptx.

Usage: python extract_pptx.py <deck.pptx> <out_dir>
Writes <out_dir>/dump.txt (UTF-8) and de-duplicated images to <out_dir>/img/.
Positions/sizes are in points (1/72 inch); a 16:9 slide is 960 x 540 pt.
"""
import hashlib
import os
import sys

from pptx import Presentation


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    prs = Presentation(src)
    seen = {}

    def walk(shapes, ind, si, f):
        for sh in shapes:
            t = sh.shape_type
            txt = ""
            if sh.has_text_frame:
                txt = " | ".join(p.text for p in sh.text_frame.paragraphs if p.text.strip())
            extra = ""
            if t == 13:  # picture
                blob = sh.image.blob
                h = hashlib.md5(blob).hexdigest()[:8]
                if h not in seen:
                    fn = f"s{si}_{h}.{sh.image.ext}"
                    seen[h] = fn
                    with open(os.path.join(out, "img", fn), "wb") as w:
                        w.write(blob)
                extra = f" IMG {seen[h]} {len(blob)//1024}KB"
            if getattr(sh, "has_table", False) and sh.has_table:
                extra = " TABLE " + str([[c.text for c in r.cells] for r in sh.table.rows])
            f.write(f"{ind}[{t}] {sh.name} pos=({sh.left//12700},{sh.top//12700}) "
                    f"sz=({sh.width//12700},{sh.height//12700}){extra} :: {txt}\n")
            if t == 6:  # group
                walk(sh.shapes, ind + "    ", si, f)

    with open(os.path.join(out, "dump.txt"), "w", encoding="utf-8") as f:
        f.write(f"slide size (pt): {prs.slide_width//12700} x {prs.slide_height//12700}\n")
        for i, s in enumerate(prs.slides, 1):
            f.write(f"\n===== SLIDE {i} layout={s.slide_layout.name}\n")
            walk(s.shapes, "  ", i, f)
            if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip():
                f.write("  NOTES: " + s.notes_slide.notes_text_frame.text + "\n")
        f.write("\n===== MASTERS / LAYOUTS (logo, header tagline, footer text live here)\n")
        for m in prs.slide_masters:
            walk(m.shapes, "  M ", 0, f)
            for lay in m.slide_layouts:
                f.write(f" layout {lay.name}\n")
                walk(lay.shapes, "   L ", 0, f)
    print(f"slides: {len(prs.slides)}  images: {len(seen)}  -> {out}")


if __name__ == "__main__":
    main()
