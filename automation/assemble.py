#!/usr/bin/env python3
"""Assembler des clips MP4 locaux approuvés. Par défaut : contrôle sans écriture."""
import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path


def run(args, capture=False, timeout=1800):
    return subprocess.run(args, check=True, capture_output=capture, text=True,
                          timeout=timeout, stdin=subprocess.DEVNULL).stdout


def probe(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-protocol_whitelist", "file",
                           "-show_streams", "-show_format", "-of", "json", str(path)],
                          capture=True, timeout=60))
    streams = data["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not video or not audio:
        raise ValueError(f"{path.name}: pistes image ET audio requises")
    duration = float(data["format"]["duration"])
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"{path.name}: durée invalide")
    return {"duration": duration, "width": video["width"], "height": video["height"],
            "video_codec": video["codec_name"], "audio_codec": audio["codec_name"],
            "video_index": video["index"], "audio_index": audio["index"]}


def plan(manifest):
    root = manifest.parent.resolve()
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("mode") not in ("real", "fiction"):
        raise ValueError("mode real ou fiction requis")
    if type(data.get("budget_eur")) not in (int, float) or data["budget_eur"] != 0:
        raise ValueError("budget additionnel doit être 0 EUR")
    if not isinstance(data.get("title"), str) or not data["title"].strip():
        raise ValueError("titre requis")
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("scenes doit être une liste non vide")
    seen, seen_paths, result = set(), set(), []
    for scene in scenes:
        if not isinstance(scene, dict):
            raise ValueError("scène invalide")
        sid = scene.get("id")
        if not isinstance(sid, str) or not sid.strip() or sid in seen:
            raise ValueError("identifiant de scène absent ou dupliqué")
        seen.add(sid)
        if scene.get("approved") is not True or scene.get("rights_confirmed") is not True:
            raise ValueError(f"{sid}: validation et droits requis")
        name = scene.get("file")
        if not isinstance(name, str) or not name:
            raise ValueError(f"{sid}: fichier absent")
        rel = Path(name)
        src = (root / rel).resolve()
        if rel.is_absolute() or not src.is_relative_to(root) or not src.is_file() or src.suffix.lower() != ".mp4":
            raise ValueError(f"{sid}: choisir un MP4 local dans le dossier du manifeste")
        if src in seen_paths:
            raise ValueError(f"{sid}: fichier répété")
        seen_paths.add(src)
        result.append((scene, src, probe(src)))
    return result


def render(root, rows):
    out = root / "export-6"
    out.mkdir(exist_ok=False)
    segments = out / "segments"
    segments.mkdir()
    timeline, elapsed = [], 0.0
    for i, (scene, src, info) in enumerate(rows, 1):
        segment = segments / f"{i:04d}.mp4"
        run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-n",
             "-protocol_whitelist", "file", "-i", str(src),
             "-map", f"0:{info['video_index']}", "-map", f"0:{info['audio_index']}",
             "-map_metadata", "-1", "-map_chapters", "-1",
             "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30",
             "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
             "-af", "apad", "-shortest", "-movflags", "+faststart", str(segment)])
        actual = probe(segment)
        if abs(actual["duration"] - info["duration"]) > .25:
            raise ValueError(f"{scene['id']}: durée modifiée de plus de 0,25 s ; revoir source")
        timeline.append({"id": scene["id"], "chapter": scene.get("chapter", ""),
                         "start_seconds": round(elapsed, 3), "duration_seconds": actual["duration"]})
        elapsed += actual["duration"]
    listing = segments / "concat.txt"
    listing.write_text("\n".join(f"file '{i:04d}.mp4'" for i in range(1, len(rows)+1)) + "\n",
                       encoding="utf-8")
    master = out / "master.mp4"
    run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-n",
         "-protocol_whitelist", "file", "-f", "concat", "-safe", "1", "-i", str(listing),
         "-map", "0:v:0", "-map", "0:a:0", "-c", "copy", "-movflags", "+faststart", str(master)])
    measured = probe(master)
    if (measured["width"], measured["height"], measured["video_codec"], measured["audio_codec"]) != (1920,1080,"h264","aac"):
        raise ValueError("master incompatible")
    if abs(measured["duration"] - elapsed) > max(.25, .05 * len(rows)):
        raise ValueError("écart de durée inattendu sur le master")
    run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-xerror",
         "-protocol_whitelist", "file", "-i", str(master), "-f", "null", "-"])
    report = {"master": "master.mp4", "technical": measured, "scene_marks": timeline,
              "human_review_required": True, "published": False}
    (out / "montage.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n",
                                     encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--render", action="store_true", help="créer un nouvel export local")
    args = parser.parse_args()
    try:
        if not shutil.which("ffprobe") or (args.render and not shutil.which("ffmpeg")):
            raise ValueError("FFmpeg/ffprobe locaux requis ; aucune installation automatique")
        manifest = args.manifest.resolve(strict=True)
        rows = plan(manifest)
        if args.render:
            render(manifest.parent, rows)
        else:
            print(json.dumps({"mode": "plan", "writes": False,
                              "duration_seconds": sum(row[2]["duration"] for row in rows),
                              "scenes": [{"id": s["id"], **info} for s, _, info in rows]},
                             ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"ARRÊT : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
