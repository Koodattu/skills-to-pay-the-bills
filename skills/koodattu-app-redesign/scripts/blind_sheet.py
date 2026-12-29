"""Make a numbered sheet of blurred phone screens for the blind look test.

Usage:  python blind_sheet.py OUT.png NAME=FILE [NAME=FILE ...]
        python blind_sheet.py sheet.png app=today.png app=detail.png food=home.png

Crops the top strip (logo), blurs until text can't be read, shuffles, numbers.
Prints the answer key to the console only, so it never sits beside the sheet.
Needs Pillow.
"""
import random, sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    sys.exit("Pillow is missing: python -m pip install pillow")

W, H = 390, 700   # one phone screen, cropped to a shared height
TOP = 70          # hides the logo strip
BLUR = 8          # at 3 headings could still be read; at 8 mostly shape and colour stay


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    out, items = sys.argv[1], []
    for arg in sys.argv[2:]:
        name, _, path = arg.partition("=")
        try:
            im = Image.open(path).convert("RGB")
        except OSError as e:
            sys.exit(f"Can't open {path}: {e}")
        im = im.resize((W, round(im.height * W / im.width)))
        im = im.crop((0, TOP, W, min(im.height, TOP + H)))
        items.append((name, im.filter(ImageFilter.GaussianBlur(BLUR))))
    random.shuffle(items)
    cols = min(6, len(items))
    rows = -(-len(items) // cols)
    sheet = Image.new("RGB", (cols * (W + 12), rows * (H + 40)), (128, 128, 128))
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(24)
    for i, (_, im) in enumerate(items):
        x, y = (i % cols) * (W + 12) + 6, (i // cols) * (H + 40)
        draw.text((x, y + 4), str(i + 1), fill="white", font=font)
        sheet.paste(im, (x, y + 34))
    sheet.save(out)
    print("KEY (keep out of the reviewer's prompt):",
          " ".join(f"{i + 1}={n}" for i, (n, _) in enumerate(items)))


main()
