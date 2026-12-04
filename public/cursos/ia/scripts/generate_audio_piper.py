#!/usr/bin/env python3
"""Generate per-lesson Spanish neural narration with local Piper TTS."""
from __future__ import annotations
import argparse, json, pathlib, subprocess, sys, urllib.request, shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
AUDIO = ROOT / "audio"
MODELS = ROOT / ".models"
VOICE = "es_MX-claude-high"
REV = "v1.0.0"
BASE = f"https://huggingface.co/rhasspy/piper-voices/resolve/{REV}/es/es_MX/claude/high"
MODEL = MODELS / f"{VOICE}.onnx"
CONFIG = MODELS / f"{VOICE}.onnx.json"
CARD = MODELS / "MODEL_CARD"

def download(url: str, path: pathlib.Path) -> None:
    if path.exists() and path.stat().st_size > 1000:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    print(f"Descargando {path.name}…")
    request = urllib.request.Request(url, headers={"User-Agent": "INNODIT-Academy/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response, path.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            out.write(chunk)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lesson", help="ID de lección, por ejemplo 01.1")
    args = parser.parse_args()
    data = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
    lessons = [lesson for module in data["modules"] for lesson in module["lessons"]]
    if args.lesson:
        lessons = [lesson for lesson in lessons if lesson["id"] == args.lesson]
        if not lessons:
            parser.error(f"No existe la lección {args.lesson}")
    if not shutil.which("piper"):
        print("Falta Piper. Ejecuta: pip install -r requirements-audio.txt", file=sys.stderr)
        return 2
    if not shutil.which("ffmpeg"):
        print("Falta ffmpeg en PATH.", file=sys.stderr)
        return 2
    download(f"{BASE}/{VOICE}.onnx", MODEL)
    download(f"{BASE}/{VOICE}.onnx.json", CONFIG)
    download(f"{BASE}/MODEL_CARD", CARD)
    AUDIO.mkdir(parents=True, exist_ok=True)
    for lesson in lessons:
        target = AUDIO / f"{lesson['id']}.mp3"
        if target.exists() and target.stat().st_size > 10000:
            print(f"Existe: {target.name} (se omite)")
            continue
        wav = AUDIO / f"{lesson['id']}.wav"
        text = f"{lesson['title']}. {lesson['narration']} "
        subprocess.run(["piper", "--model", str(MODEL), "--config", str(CONFIG),
                        "--output_file", str(wav)], input=text, text=True, check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                        "-codec:a", "libmp3lame", "-q:a", "4", str(target)], check=True)
        wav.unlink(missing_ok=True)
        if target.stat().st_size < 10000:
            raise RuntimeError(f"Audio sospechosamente pequeño: {target}")
        print(f"OK {target.name}: {target.stat().st_size:,} bytes")
    print("Narraciones generadas. Escucha y revisa pronunciación antes de distribuir.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
