"""Measure how alike several apps look, from screenshots only.

Usage:  python family_check.py NAME=GLOB [NAME=GLOB ...]
        python family_check.py gym="C:/shots/gym/*.png" food="C:/shots/food/*.png"

Reads flat UI pixels (photos and gradients are skipped), finds each app's page
background, text colour and main accent in light and dark mode, and prints the
distance between every pair. Needs Pillow. Reads images only, writes nothing.
"""
import collections, glob, itertools, math, sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow is missing: python -m pip install pillow")

WIDTH = 480          # wide enough to keep button fills, small enough to be quick
STEP = 8             # merge colours closer than JPEG noise
CHROMA_MIN = 0.045   # below this OKLab chroma a colour reads as neutral
BG_TWIN = 0.035      # OKLab distance; about 0.02 is just noticeable side by side
HUE_TWIN = 25        # degrees; closer accents share one colour name


def oklab(rgb):
    r, g, b = [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
               for c in (v / 255 for v in rgb)]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def flat_colours(path):
    im = Image.open(path).convert("RGB")
    if im.width > WIDTH:
        im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.NEAREST)
    px, w, h = im.load(), im.width, im.height
    q = lambda p: tuple(round(c / STEP) * STEP for c in p)
    count, exact = collections.Counter(), collections.defaultdict(collections.Counter)
    for y in range(h - 1):
        for x in range(w - 1):
            a = q(px[x, y])
            if a == q(px[x + 1, y]) == q(px[x, y + 1]):
                count[a] += 1
                exact[a][px[x, y]] += 1
    return count, exact


def profile(paths):
    modes = {}
    for p in paths:
        count, exact = flat_colours(p)
        if not count:
            continue
        real = lambda c: tuple(min(255, v) for v in exact[c].most_common(1)[0][0])
        bg = count.most_common(1)[0][0]
        mode = "light" if oklab(real(bg))[0] > 0.6 else "dark"
        m = modes.setdefault(mode, {"bg": collections.Counter(), "acc": collections.Counter()})
        m["bg"][real(bg)] += 1
        for c, n in count.items():
            lab = oklab(real(c))
            if math.hypot(lab[1], lab[2]) >= CHROMA_MIN and n > 40:
                m["acc"][real(c)] += n
    out = {}
    for mode, m in modes.items():
        hues = collections.Counter()
        for c, n in m["acc"].items():
            _, a, b = oklab(c)
            hues[round(math.degrees(math.atan2(b, a)) % 360 / 15) * 15 % 360] += n * math.hypot(a, b)
        out[mode] = {"bg": m["bg"].most_common(1)[0][0],
                     "hue": hues.most_common(1)[0][0] if hues else None}
    return out


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    apps = {}
    for arg in sys.argv[1:]:
        name, _, pattern = arg.partition("=")
        paths = sorted(glob.glob(pattern))
        if not paths:
            sys.exit(f"No images match {pattern}")
        apps[name] = profile(paths)
    hexed = lambda c: "#%02X%02X%02X" % c
    for mode in ("light", "dark"):
        have = {n: p[mode] for n, p in apps.items() if mode in p}
        if not have:
            continue
        print(f"\n{mode.upper()} MODE")
        for n, p in have.items():
            print(f"  {n:14} background {hexed(p['bg'])}   accent hue {p['hue']}")
        for (a, pa), (b, pb) in itertools.combinations(have.items(), 2):
            d = math.dist(oklab(pa["bg"]), oklab(pb["bg"]))
            dh = None
            if pa["hue"] is not None and pb["hue"] is not None:
                dh = abs(pa["hue"] - pb["hue"]); dh = min(dh, 360 - dh)
            same_bg, same_hue = d < BG_TWIN, dh is not None and dh <= HUE_TWIN
            # Two white pages prove nothing; two matching tinted darks do.
            verdict = ("TWINS" if same_bg and same_hue
                       else "same background" if same_bg and mode == "dark" else "")
            if verdict:
                print(f"    {a} / {b}: background distance {d:.3f}, accent gap {dh}  -> {verdict}")


main()
