"""Generate images through the local Codex CLI, and prepare them for use.

Images are billed to the ChatGPT plan that Codex is signed in with, so
`generate` makes exactly one image per run and stops when the plan runs low.

  imagegen.py quota
  imagegen.py generate --brief .koodattu-imagegen/crt.txt --out .koodattu-imagegen/crt.png [--ref style.png ...] [--transparent]
  imagegen.py cut .koodattu-imagegen/sheet.png --names crt,cd,phone,vhs --out-dir .koodattu-imagegen/cut
  imagegen.py export .koodattu-imagegen/crt.png --out public/images/crt.webp --width 900

Exit codes: 0 done, 1 failed, 3 stopped by a spending guard (ask the user).
"""

import argparse
import hashlib
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

# The relay only passes the brief to the image tool, so it needs little thinking.
MODEL = "gpt-6.3-astra"
EFFORT = "low"
# Codex work shares the same limit. Past it, paid credits may be spent.
PLAN_LIMIT_PERCENT = 80
# Set by the user: room for a design session. More needs a yes.
IMAGES_PER_HOUR = 40
# A normal image takes about a minute.
TIMEOUT_SECONDS = 540

CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
LEDGER = Path.home() / ".claude" / "koodattu-imagegen" / "ledger.jsonl"
# Briefs and raw images live here in a project, out of git.
WORK_DIR = ".koodattu-imagegen"


def stop(message, code=1):
    print(message, file=sys.stderr)
    sys.exit(code)


def ignore_work_dir(path):
    """Give the work folder its own .gitignore, so the project's file stays as it is."""
    path = path.resolve()
    for folder in (path, *path.parents):
        if folder.name == WORK_DIR:
            folder.mkdir(parents=True, exist_ok=True)
            ignore = folder / ".gitignore"
            if not ignore.exists():
                ignore.write_text("*\n", "utf-8")
            return


def find_codex():
    codex = shutil.which("codex")
    if not codex:
        stop("Codex CLI not found. Install it and run `codex login`.")
    return codex


def read_ledger():
    if not LEDGER.exists():
        return []
    return [json.loads(line) for line in LEDGER.read_text("utf-8").splitlines() if line.strip()]


def read_plan(codex):
    """Ask Codex for the plan's usage. This makes no model call."""
    process = subprocess.Popen(
        [codex, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
    )
    lines = queue.Queue()

    def pump():
        for line in process.stdout:
            lines.put(line)
        lines.put("{}")  # Codex exited: wake the reader instead of letting it time out.

    threading.Thread(target=pump, daemon=True).start()

    def call(request_id, method, params=None):
        process.stdin.write(json.dumps({"id": request_id, "method": method, "params": params}) + "\n")
        process.stdin.flush()
        deadline = time.time() + 20
        while True:
            reply = json.loads(lines.get(timeout=max(0.1, deadline - time.time())))
            if not reply:
                raise OSError("Codex exited")
            if reply.get("id") == request_id:
                return reply["result"]

    try:
        client = {"name": "koodattu-imagegen", "title": "koodattu-imagegen", "version": "1"}
        call(1, "initialize", {"clientInfo": client})
        process.stdin.write('{"method":"initialized"}\n')
        result = call(2, "account/rateLimits/read")
        limits = result["rateLimits"]
        windows = [w for w in (limits.get("primary"), limits.get("secondary")) if w]
        fullest = max(windows, key=lambda w: w["usedPercent"])
        return {
            "used": fullest["usedPercent"],
            "resets": datetime.fromtimestamp(fullest["resetsAt"]).strftime("%a %d %b %H:%M"),
            "allowed": result.get("ordinaryUsageAllowed", True),
        }
    except (queue.Empty, KeyError, ValueError, TypeError, OSError):
        return None
    finally:
        process.kill()


def describe_plan(plan):
    if not plan:
        return "Plan usage: unknown"
    return f"Plan usage: {plan['used']}%, resets {plan['resets']}"


def check_spending(plan):
    """Return why this image needs the user's approval, or None."""
    recent = [e for e in read_ledger() if time.time() - e["time"] < 3600]
    if len(recent) >= IMAGES_PER_HOUR:
        return f"{len(recent)} images were already made in the last hour (guard: {IMAGES_PER_HOUR})."
    if not plan:
        return "Codex did not report the plan's usage. Check `codex login status`."
    if not plan["allowed"] or plan["used"] >= PLAN_LIMIT_PERCENT:
        return f"{describe_plan(plan)} (guard: {PLAN_LIMIT_PERCENT}%). Going on may spend paid credits."
    return None


def describe_image(path):
    from PIL import Image

    with Image.open(path) as image:
        size = f"{image.width}x{image.height}"
        if "A" not in image.getbands():
            return size, False
        histogram = image.getchannel("A").histogram()
    clear = sum(histogram[:4]) / sum(histogram)
    return f"{size}, {clear:.0%} transparent", clear > 0.01


def run_codex(codex, brief, refs, transparent):
    parts = [
        "Call the built-in image_gen tool exactly once, using the brief below as its prompt, word for word.",
        "Make one image: no variants, no retries. Do not run commands or touch files; the image is collected for you.",
        "Reply with `done`, or with the error if the tool fails.",
    ]
    if refs:
        parts.append(f"The brief refers to the {len(refs)} attached image(s) as Image 1, Image 2 and so on, in order. "
                     "Pass them to the tool.")
    if transparent:
        parts.append("Ask the tool for a transparent background.")
    command = [
        codex, "exec", "--json", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
        # Leave out personal settings, MCP servers and project notes: they only add tokens.
        "--ignore-user-config", "-c", "project_doc_max_bytes=0",
        "--model", MODEL, "-c", f'model_reasoning_effort="{EFFORT}"',
    ]
    for ref in refs:
        command += ["--image", str(ref)]
    # The prompt goes through stdin: --image would swallow a trailing argument.
    command.append("-")
    prompt = "\n".join(parts) + f"\n\n<brief>\n{brief}\n</brief>\n"
    try:
        output = subprocess.run(
            command, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT_SECONDS,
        ).stdout
    except subprocess.TimeoutExpired as error:
        output = error.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", "replace")

    thread, messages = None, []
    for line in output.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        thread = event.get("thread_id", thread)
        item = event.get("item", {})
        if event.get("type") in ("error", "turn.failed") or item.get("type") == "agent_message":
            messages.append(item.get("text") or event.get("message") or json.dumps(event.get("error")))
    folder = CODEX_HOME / "generated_images" / thread if thread else None
    images = sorted(folder.glob("*.png"), key=lambda p: p.stat().st_mtime) if folder and folder.exists() else []
    return images, messages[-1] if messages else "Codex gave no answer."


def generate(args):
    ignore_work_dir(args.out)
    brief = args.brief.read_text("utf-8").strip()
    if not brief:
        stop(f"{args.brief} is empty.")
    for ref in args.ref:
        if not ref.is_file():
            stop(f"Reference image not found: {ref}")
    if args.out.suffix.lower() != ".png":
        stop("--out must be a .png. Use `export` for WebP.")
    if args.out.exists():
        stop(f"{args.out} exists. Choose a new name so the earlier version is kept.")

    digest = hashlib.sha256(f"{brief}\0{args.transparent}".encode())
    for ref in args.ref:
        digest.update(ref.read_bytes())
    key = digest.hexdigest()
    if not args.again:
        for entry in read_ledger():
            if entry["key"] == key and entry["image"] and Path(entry["image"]).exists():
                stop(f"This exact brief already made {entry['image']}. Use that image, change the brief, "
                     "or pass --again for a second take.")

    codex = find_codex()
    plan = read_plan(codex)
    reason = check_spending(plan)
    if reason and not args.approved:
        stop(f"Stopped before spending: {reason}\nAsk the user, and pass --approved only if they say yes.", 3)

    started = time.time()
    images, message = run_codex(codex, brief, [ref.resolve() for ref in args.ref], args.transparent)
    source = images[-1] if images else None
    # Log failures too: the image may have been billed even if it never arrived.
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as ledger:
        entry = {"time": started, "key": key, "image": str(source) if source else None,
                 "out": str(args.out.resolve()), "refs": [str(r.resolve()) for r in args.ref], "brief": brief}
        ledger.write(json.dumps(entry, ensure_ascii=False) + "\n")
    if not source:
        stop(f"No image arrived. Codex said: {message}\nThis may still have used quota, so find the cause before retrying.")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, args.out)
    summary, has_alpha = describe_image(args.out)
    print(f"Saved {args.out} ({summary}) in {time.time() - started:.0f}s")
    if len(images) > 1:
        print(f"Codex made {len(images)} images instead of 1; the others are in {source.parent}")
    if args.transparent and not has_alpha:
        print("WARNING: the background is not transparent.")
    print(describe_plan(read_plan(codex)))


def quota(_args):
    entries = read_ledger()
    week = sum(time.time() - e["time"] < 7 * 86400 for e in entries)
    hour = sum(time.time() - e["time"] < 3600 for e in entries)
    print(describe_plan(read_plan(find_codex())))
    print(f"Images made with this skill: {hour} in the last hour, {week} in the last 7 days")


def clean_alpha(image):
    """Codex returns alpha 250-254 for solid areas and 1-3 for empty ones."""
    alpha = image.getchannel("A").point(lambda a: max(0, min(255, round((a - 3) * 255 / 247))))
    image.putalpha(alpha)
    return image


def cut(args):
    import numpy as np
    from PIL import Image
    from scipy import ndimage

    ignore_work_dir(args.out_dir)
    names = [name.strip() for name in args.names.split(",") if name.strip()]
    image = clean_alpha(Image.open(args.sheet).convert("RGBA"))
    pixels = np.array(image)
    solid = pixels[:, :, 3] > 8
    if solid.all():
        stop(f"{args.sheet} has no transparent background, so there is nothing to cut along.")
    # Objects may stray over the grid lines, so follow the empty space between
    # them instead. Growing the mask first keeps loose parts with their object.
    labels, count = ndimage.label(ndimage.binary_dilation(solid, iterations=args.join))
    labels[~solid] = 0
    sizes = ndimage.sum(solid, labels, range(1, count + 1)) if count else []
    objects = []
    for index, box in enumerate(ndimage.find_objects(labels)):
        if box and sizes[index] > solid.size * 0.001:
            objects.append({"label": index + 1, "box": box, "top": box[0].start, "bottom": box[0].stop,
                            "x": (box[1].start + box[1].stop) / 2})
    # Reading order: an object joins a row when its middle is within that row.
    rows = []
    for item in sorted(objects, key=lambda o: o["top"] + o["bottom"]):
        middle = (item["top"] + item["bottom"]) / 2
        if rows and middle < rows[-1][0]["bottom"]:
            rows[-1].append(item)
        else:
            rows.append([item])
    ordered = [item for row in rows for item in sorted(row, key=lambda o: o["x"])]
    if len(ordered) != len(names):
        found = "; ".join(f"x{o['box'][1].start}-{o['box'][1].stop} y{o['top']}-{o['bottom']}" for o in ordered)
        stop(f"Found {len(ordered)} objects for {len(names)} names: {found}\n"
             "Too many: raise --join. Too few: objects touch, so lower --join or crop them apart.")
    targets = [args.out_dir / f"{name}.png" for name in names]
    taken = [str(t) for t in targets if t.exists()]
    if taken:
        stop(f"Already exists: {', '.join(taken)}")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    height, width = solid.shape
    for item, target in zip(ordered, targets):
        ys, xs = item["box"]
        piece = pixels[ys, xs].copy()
        piece[labels[ys, xs] != item["label"]] = 0
        Image.fromarray(piece).save(target)
        edge = ys.start == 0 or xs.start == 0 or ys.stop == height or xs.stop == width
        print(f"{target} {piece.shape[1]}x{piece.shape[0]}" + (" WARNING: cropped by the sheet's edge" if edge else ""))


def export(args):
    from PIL import Image

    if args.out.exists() and not args.overwrite:
        stop(f"{args.out} exists. Pass --overwrite to replace it.")
    image = Image.open(args.image)
    image = clean_alpha(image.convert("RGBA")) if "A" in image.getbands() else image.convert("RGB")
    if args.trim and image.mode == "RGBA":
        image = image.crop(image.getchannel("A").getbbox())
    if args.width and args.width > image.width:
        print(f"Kept at {image.width}px: enlarging to {args.width}px would only blur it.")
    elif args.width:
        image = image.resize((args.width, round(image.height * args.width / image.width)), Image.LANCZOS)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out, quality=args.quality)
    print(f"{args.out} {image.width}x{image.height} {args.out.stat().st_size // 1024} KB")


def main():
    # Paths and briefs can hold characters the Windows console code page lacks.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)

    command = commands.add_parser("quota", help="show plan usage; free")
    command.set_defaults(run=quota)

    command = commands.add_parser("generate", help="make one image")
    command.add_argument("--brief", type=Path, required=True, help="UTF-8 text file")
    command.add_argument("--out", type=Path, required=True, help="new .png file")
    command.add_argument("--ref", type=Path, action="append", default=[], help="image to match or edit; repeatable")
    command.add_argument("--transparent", action="store_true")
    command.add_argument("--again", action="store_true", help="allow a second take of the same brief")
    command.add_argument("--approved", action="store_true", help="the user agreed to go past a spending guard")
    command.set_defaults(run=generate)

    command = commands.add_parser("cut", help="split a transparent sheet into objects; free")
    command.add_argument("sheet", type=Path)
    command.add_argument("--names", required=True, help="comma-separated, in reading order")
    command.add_argument("--out-dir", type=Path, required=True)
    command.add_argument("--join", type=int, default=4, help="treat parts closer than twice this many pixels as one object")
    command.set_defaults(run=cut)

    command = commands.add_parser("export", help="clean, shrink and convert an image; free")
    command.add_argument("image", type=Path)
    command.add_argument("--out", type=Path, required=True, help=".webp, .avif, .png or .jpg")
    command.add_argument("--width", type=int)
    command.add_argument("--quality", type=int, default=82)
    command.add_argument("--trim", action="store_true", help="crop to the visible object")
    command.add_argument("--overwrite", action="store_true")
    command.set_defaults(run=export)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
