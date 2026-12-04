#!/usr/bin/env python3
"""Generate Spanish Piper MP3 narrations and sentence-aligned WebVTT subtitles."""
from __future__ import annotations
import argparse, json, pathlib, subprocess, sys, urllib.request, shutil, tempfile, wave, re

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

def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]

def wav_duration(path: pathlib.Path) -> float:
    with wave.open(str(path), "rb") as audio:
        return audio.getnframes() / audio.getframerate()

def timestamp(seconds: float) -> str:
    millis = round(seconds * 1000)
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"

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
        subtitles = AUDIO / f"{lesson['id']}.vtt"
        if target.exists() and target.stat().st_size > 10000 and subtitles.exists():
            print(f"Existe: {target.name} (se omite)")
            continue
        narration = " ".join([lesson["title"], lesson["narration"], lesson["visual"]])
        parts = split_sentences(narration)
        with tempfile.TemporaryDirectory(prefix=f"piper-{lesson['id']}-", dir=AUDIO) as temp:
            temp_dir = pathlib.Path(temp)
            segment_files = []
            cues = []
            elapsed = 0.0
            for index, sentence in enumerate(parts):
                wav_path = temp_dir / f"{index:03d}.wav"
                subprocess.run(
                    ["piper", "--model", str(MODEL), "--config", str(CONFIG), "--output_file", str(wav_path)],
                    input=sentence, text=True, check=True
                )
                duration = wav_duration(wav_path)
                segment_files.append(wav_path)
                cues.append((elapsed, elapsed + duration, sentence))
                elapsed += duration
            concat_list = temp_dir / "concat.txt"
            concat_list.write_text(
                "".join(f"file '{path.as_posix()}'\n" for path in segment_files),
                encoding="utf-8"
            )
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                 "-i", str(concat_list), "-codec:a", "libmp3lame", "-q:a", "4", str(target)],
                check=True
            )
            vtt = ["WEBVTT", ""]
            for start, end, sentence in cues:
                vtt.extend([f"{timestamp(start)} --> {timestamp(end)}", sentence, ""])
            subtitles.write_text("\n".join(vtt), encoding="utf-8")
        if target.stat().st_size < 10000:
            raise RuntimeError(f"Audio sospechosamente pequeño: {target}")
        print(f"OK {target.name} + {subtitles.name}: {target.stat().st_size:,} bytes")
    print("Narraciones y subtítulos generados. Escucha y revisa pronunciación antes de distribuir.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
