"""Builds the Victory Wall from the photos in img/victories/.

Garrett uploads approved photos to img/victories/ on GitHub. This script
(run by the "Build Victory Wall" action) makes each one web-ready:

  * turns it upright, shrinks it to at most 1600 px on the long side and
    saves it as a JPEG (iPhone HEIC photos included);
  * strips all hidden photo data, including the GPS location;
  * renames it victory-<date>-<code>.jpg, so no member's name ends up in
    a public file name;

then writes data/victories.json, newest first, which the Victory Wall page
and the home page read. Delete a photo from the folder and it leaves the
wall the next time this runs.
"""
import datetime
import hashlib
import json
import os
import sys

from PIL import Image, ImageOps

try:
    from pillow_heif import register_heif_opener  # iPhone photos
    register_heif_opener()
except ImportError:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "img", "victories")
DATA = os.path.join(ROOT, "data", "victories.json")
MAX_SIDE = 1600
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".gif"}


def is_clean(path):
    """True when a file is already one of ours: renamed, small, no metadata."""
    name = os.path.basename(path)
    if not (name.startswith("victory-") and name.endswith(".jpg")):
        return False
    with Image.open(path) as im:
        return max(im.size) <= MAX_SIDE and not im.getexif() and "icc_profile" not in im.info


def clean(path, today):
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode != "RGB":
            bg = Image.new("RGB", im.size, (255, 255, 255))
            rgba = im.convert("RGBA")
            bg.paste(rgba, mask=rgba.split()[3])
            im = bg
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
        code = hashlib.sha1(im.tobytes()).hexdigest()[:8]
        out = os.path.join(FOLDER, "victory-%s-%s.jpg" % (today, code))
        # Saving without exif= or icc_profile= drops every bit of metadata.
        im.save(out, "JPEG", quality=82, optimize=True, progressive=True)
    if os.path.abspath(out) != os.path.abspath(path):
        os.remove(path)
    print("cleaned", os.path.basename(path), "->", os.path.basename(out))
    return out


def main():
    today = datetime.date.today().strftime("%Y%m%d")
    os.makedirs(FOLDER, exist_ok=True)
    try:
        with open(DATA) as f:
            old = {p["src"]: p for p in json.load(f).get("photos", [])}
    except (OSError, ValueError):
        old = {}

    files = []
    for name in sorted(os.listdir(FOLDER)):
        path = os.path.join(FOLDER, name)
        if name.startswith(".") or os.path.splitext(name)[1].lower() not in PHOTO_EXT:
            continue
        try:
            files.append(path if is_clean(path) else clean(path, today))
        except Exception as e:  # a broken upload shouldn't stop the wall
            print("skipped", name, "-", e, file=sys.stderr)

    photos = []
    for path in files:
        src = "img/victories/" + os.path.basename(path)
        with Image.open(path) as im:
            w, h = im.size
        added = old.get(src, {}).get("added") or os.path.basename(path)[8:16]
        photos.append({"src": src, "w": w, "h": h, "added": added})
    # Newest first; within a day, keep the order they were uploaded in.
    photos.sort(key=lambda p: p["added"], reverse=True)

    with open(DATA, "w") as f:
        json.dump({"photos": photos}, f, indent=1)
        f.write("\n")
    print(len(photos), "photos on the wall")


if __name__ == "__main__":
    main()
