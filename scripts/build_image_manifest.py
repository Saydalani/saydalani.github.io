#!/usr/bin/env python3
"""Build images/manifest.json from Medicines/ (product photos) and
By_scientific_name/*/Examples/ (generic example photos per ingredient).

The app only shows a photo when its path is in the manifest, so photos you
upload to Medicines/ appear automatically after the workflow runs.

Matching is forgiving: the expected path from data.json
(e.g. Medicines/Augmentin/Augmentin_625mg_Tablets.webp) also matches a file that
differs only in letter case, spaces vs hyphens/underscores, or extension
(.jpg/.png/.webp/.avif). Such files are written to "map".

Also writes reports/images_report.md and reports/images_missing.csv.
"""
from __future__ import annotations

import csv
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTS = {".webp", ".jpg", ".jpeg", ".png", ".avif"}


def key(path: str) -> str:
    p = Path(path)
    return re.sub(r"[\s_\-]+", "", str(p.with_suffix("")).lower())


USER_NAME = re.compile(r"^([dp]-[A-Za-z0-9_-]+?)__[A-Za-z0-9]+\.(jpg|jpeg|png|webp)$")


def user_photos(data: dict) -> dict[str, list[str]]:
    """Photos the site owner added from the app ("My photos"). A ZIP uploaded to
    user-photos/ is unpacked here; only files named <drug key>__<id>.jpg are taken."""
    base = ROOT / "user-photos"
    out: dict[str, list[str]] = {}
    if not base.exists():
        return out
    known = {"d-" + g["id"] for g in data["g"]} | {"p-" + p["id"] for p in data["p"]}
    for z in sorted(base.rglob("*.zip")):
        try:
            with zipfile.ZipFile(z) as zf:
                for i in zf.infolist():
                    name = Path(i.filename).name
                    if USER_NAME.match(name) and i.file_size < 12_000_000:
                        (base / name).write_bytes(zf.read(i))
        except zipfile.BadZipFile:
            print("not a ZIP file:", z.name)
            continue
        z.unlink()
    for f in sorted(base.iterdir()):
        m = USER_NAME.match(f.name)
        if m and m.group(1) in known:
            out.setdefault(m.group(1), []).append(f.relative_to(ROOT).as_posix())
    return out


def main() -> int:
    data = json.loads((ROOT / "data.json").read_text("utf-8"))
    expected: dict[str, tuple[str, str]] = {}
    for p in data["p"]:
        for v in p.get("v", []):
            if v.get("img"):
                expected[v["img"]] = (v["id"], p["n"])
    for b in data["b"]:
        if b.get("img"):                      # department items without a reference photo have none
            expected.setdefault(b["img"], (b["bid"], b["n"]))
    examples = {e[0] for g in data["g"] for e in g.get("ex", [])}
    examples |= {v["img"] for p in data["p"] if p.get("jo") for v in p["v"] if v.get("img")}

    files = []
    for folder in ("Medicines", "By_scientific_name", "Jordan_v4"):
        base = ROOT / folder
        if base.exists():
            files += sorted(
                f.relative_to(ROOT).as_posix()
                for f in base.rglob("*") if f.is_file() and f.suffix.lower() in EXTS
            )
    fileset = set(files)
    by_key = {}
    for f in files:
        by_key.setdefault(key(f), f)

    mapping, found, missing = {}, set(), []
    for exp, (vid, name) in sorted(expected.items()):
        if exp in fileset:
            found.add(exp)
        elif key(exp) in by_key:
            mapping[exp] = by_key[key(exp)]
            found.add(by_key[key(exp)])
        else:
            missing.append((vid, name, exp))
    extra = [f for f in files if f not in found and f not in examples]

    out = {"files": files, "map": mapping, "user": user_photos(data)}
    (ROOT / "images").mkdir(exist_ok=True)
    (ROOT / "images" / "manifest.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")

    (ROOT / "reports").mkdir(exist_ok=True)
    with open(ROOT / "reports" / "images_missing.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "expected_path"])
        w.writerows(missing)
    rep = [
        "# تقرير الصور – Images report", "",
        f"- ملفات الصور (Medicines + By_scientific_name + Jordan_v4): **{len(files)}**",
        f"- صور مربوطة بأدوية التطبيق: **{len(expected) - len(missing)} / {len(expected)}**"
        f" (منها {len(mapping)} بتسمية مختلفة شوي وانربطت تلقائياً)",
        f"- صور صاحب الموقع (user-photos): {sum(len(v) for v in out['user'].values())} لـ {len(out['user'])} دوا",
        f"- ناقصة: {len(missing)} → reports/images_missing.csv",
        f"- صور أمثلة للمواد (By_scientific_name): {sum(1 for f in files if f in examples)}",
        f"- ملفات ما انربطت بأي دواء (راجع الاسم): {len(extra)}",
    ] + [f"  - {e}" for e in extra[:50]]
    text = "\n".join(rep) + "\n"
    (ROOT / "reports" / "images_report.md").write_text(text, "utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
