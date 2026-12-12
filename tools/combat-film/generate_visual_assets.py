#!/usr/bin/env python3
"""Generate repository-hosted visual evidence sheets from combat-film source MP4s.

Requires ffmpeg/ffprobe and Pillow. Safe to rerun: only generated files under
SCENE-XXX/assets, the visual-assets index, and scene-overview asset links change.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
SOURCE_RE = re.compile(r"testvideo-scene-(\\d{3})\\.mp4$", re.IGNORECASE)


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return result.stdout.strip()


def probe(path: Path) -> dict:
    raw = run([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration",
        "-of", "json", str(path)
    ])
    data = json.loads(raw)
    video = next((s for s in data.get("streams", []) if s.get("codec_name")), {})
    duration = float(data.get("format", {}).get("duration", 0) or 0)
    numerator, denominator = (video.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    fps = float(numerator) / max(float(denominator), 1.0)
    frames = int(video.get("nb_frames", 0) or 0)
    if not frames and fps and duration:
        frames = round(fps * duration)
    return {
        "duration": duration, "fps": fps, "frames": frames,
        "width": int(video.get("width", 0) or 0),
        "height": int(video.get("height", 0) or 0),
        "codec": video.get("codec_name", "unknown"),
    }


def make_sheet(images: list[Path], timestamps: list[float], frame_numbers: list[int], out: Path) -> None:
    columns, thumb_w, thumb_h, label_h = 4, 320, 180, 28
    rows = math.ceil(len(images) / columns)
    sheet = Image.new("RGB", (columns * thumb_w, rows * (thumb_h + label_h)), (22, 25, 31))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 14)
    except OSError:
        font = ImageFont.load_default()
    for i, path in enumerate(images):
        with Image.open(path) as source:
            tile = ImageOps.fit(source.convert("RGB"), (thumb_w, thumb_h), method=Image.Resampling.LANCZOS)
        x, y = (i % columns) * thumb_w, (i // columns) * (thumb_h + label_h)
        sheet.paste(tile, (x, y))
        draw.text((x + 8, y + thumb_h + 5),
                  f"f~{frame_numbers[i]:04d}  {timestamps[i]:.2f}s",
                  fill=(245, 245, 245), font=font)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, "JPEG", quality=78, optimize=True, progressive=True)


def process(source: Path, repo_root: Path, max_samples: int, keyframe_count: int) -> tuple[str, str]:
    match = SOURCE_RE.match(source.name)
    if not match:
        raise ValueError(f"Unexpected source name: {source.name}")
    scene = match.group(1)
    meta = probe(source)
    if meta["fps"] <= 0 or meta["duration"] <= 0:
        raise RuntimeError(f"Could not read video timing metadata: {source}")

    sample_count = min(max(meta["frames"], 1), max_samples)
    sample_fps = min(meta["fps"], sample_count / meta["duration"])
    out_dir = repo_root / "analysis" / "combat-film" / "02-scenes" / f"SCENE-{scene}" / "assets"
    key_dir = out_dir / "keyframes"
    out_dir.mkdir(parents=True, exist_ok=True)
    key_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=f"scene-{scene}-") as tmp_name:
        tmp = Path(tmp_name)
        pattern = tmp / "sample-%04d.jpg"
        run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
            "-vf", f"fps={sample_fps:.8f},scale=640:-2", "-q:v", "4", str(pattern)
        ])
        samples = sorted(tmp.glob("sample-*.jpg"))
        if not samples:
            raise RuntimeError(f"No preview frames extracted from {source}")
        timestamps = [i / sample_fps for i in range(len(samples))]
        frame_numbers = [min(max(round(t * meta["fps"]), 0), max(meta["frames"] - 1, 0)) for t in timestamps]
        make_sheet(samples, timestamps, frame_numbers, out_dir / "contact-sheet.jpg")

        chosen = sorted(set(round(i * (len(samples) - 1) / max(keyframe_count - 1, 1))
                            for i in range(min(keyframe_count, len(samples)))))
        key_rows = []
        for number, sample_index in enumerate(chosen, start=1):
            filename = f"keyframe-{number:02d}-f{frame_numbers[sample_index]:04d}.jpg"
            with Image.open(samples[sample_index]) as im:
                im.convert("RGB").save(key_dir / filename, "JPEG", quality=82, optimize=True)
            key_rows.append((timestamps[sample_index], frame_numbers[sample_index], filename))

    source_rel = f"../../../../../{source.name}"
    md = [
        f"# Repères visuels — SCENE-{scene}", "",
        f"Source : [{source.name}]({source_rel})  ",
        f"Métadonnées : {meta['duration']:.3f} s · {meta['fps']:.3f} i/s · "
        f"{meta['width']} × {meta['height']} · {meta['frames']} images · {meta['codec']}.", "",
        f"Images sélectionnées pour la planche : {len(samples)}. Les vignettes sont des repères "
        "de navigation ; se reporter au registre d'images de la scène pour l'analyse temporelle.", "",
        "## Planche-contact", "",
        "![Planche-contact de la séquence](contact-sheet.jpg)", "",
        "## Images-clés", "",
        "| Temps | Image source approx. | Fichier |",
        "|---:|---:|---|"
    ]
    for timestamp, frame_number, filename in key_rows:
        md.append(f"| {timestamp:.3f} s | {frame_number} | [Ouvrir l'image]({f'keyframes/{filename}'}) |")
    (out_dir / "visual-evidence.md").write_text("\\n".join(md) + "\\n", encoding="utf-8")

    overview = repo_root / "analysis" / "combat-film" / "02-scenes" / f"SCENE-{scene}" / "scene-overview.md"
    if overview.exists():
        text = overview.read_text(encoding="utf-8")
        link = "> Repères visuels et planche-contact : [ouvrir les images de la scène](assets/visual-evidence.md)"
        if "visual-evidence.md" not in text:
            lines = text.splitlines()
            insert_at = 1 if lines and lines[0].startswith("# ") else 0
            lines[insert_at + 1:insert_at + 1] = ["", link]
            overview.write_text("\\n".join(lines) + "\\n", encoding="utf-8")
    return scene, f"{meta['duration']:.3f}s, {meta['frames']} frames, {len(samples)} previews"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--scene", help="Only process one scene number, e.g. 006")
    parser.add_argument("--max-samples", type=int, default=48)
    parser.add_argument("--keyframes", type=int, default=6)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    sources = sorted(repo_root.glob("testvideo-scene-*.mp4"))
    if args.scene:
        scene_number = args.scene.zfill(3)
        sources = [p for p in sources if SOURCE_RE.match(p.name)
                   and SOURCE_RE.match(p.name).group(1) == scene_number]
    if not sources:
        raise SystemExit("No matching testvideo-scene-*.mp4 source files found.")

    rows = [process(source, repo_root, args.max_samples, args.keyframes) for source in sources]
    index = [
        "# Index des repères visuels", "",
        "Les planches-contact et images-clés sont générées depuis les MP4 stockés à la racine du dépôt. "
        "Elles servent de navigation visuelle ; les dossiers de scène contiennent l'analyse et les limites de preuve.", "",
        "| Clip | Repères visuels |", "|---|---|"
    ]
    for scene, summary in rows:
        index.append(f"| [SCENE-{scene}](02-scenes/SCENE-{scene}/assets/visual-evidence.md) | {summary} |")
    (repo_root / "analysis" / "combat-film" / "visual-assets-index.md").write_text(
        "\\n".join(index) + "\\n", encoding="utf-8"
    )

    readme = repo_root / "analysis" / "combat-film" / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        marker = "## Visual evidence assets"
        if marker not in text:
            addition = (
                "\\n\\n## Visual evidence assets\\n\\n"
                "Open [the visual-assets index](visual-assets-index.md) for repository-hosted "
                "contact sheets and keyframes for the source clips. The sheets are generated "
                "from the MP4 files; scene descriptions remain in each SCENE-XXX dossier.\\n"
            )
            readme.write_text(text.rstrip() + addition, encoding="utf-8")


if __name__ == "__main__":
    main()
