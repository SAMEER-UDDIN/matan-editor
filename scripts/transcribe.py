"""Transcribe a clip with word-level timestamps.

Usage:
    python scripts/transcribe.py raw/video.mp4 [--model large-v3] [--start 0] [--end 0]

Writes next to the video:
    <name>.words.json   [{"s": start, "e": end, "w": "word"}, ...]  (source time, seconds)
    <name>.transcript.txt  one line per sentence: [mm:ss.s] text   (easy to skim for moments)
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile


def extract_audio(src, start, end, dst):
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if start:
        cmd += ["-ss", str(start)]
    cmd += ["-i", src]
    if end:
        cmd += ["-t", str(end - start)]
    cmd += ["-vn", "-ac", "1", "-ar", "16000", dst]
    subprocess.run(cmd, check=True)


def add_cuda_dlls():
    """On Windows, make the pip-installed NVIDIA libraries (cuBLAS, cuDNN) findable."""
    import glob
    import site
    for sp in site.getsitepackages() + [site.getusersitepackages()]:
        for d in glob.glob(os.path.join(sp, "nvidia", "*", "bin")):
            os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]
            if hasattr(os, "add_dll_directory"):
                os.add_dll_directory(d)


def load_model(name):
    add_cuda_dlls()
    from faster_whisper import WhisperModel
    try:
        return WhisperModel(name, device="cuda", compute_type="float16"), "cuda"
    except Exception as e:  # no CUDA libraries: fall back to CPU
        print(f"GPU not available ({e}); using CPU", file=sys.stderr)
        return WhisperModel(name if name != "large-v3" else "small", device="cpu", compute_type="int8"), "cpu"


def fmt(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=0.0)
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()

    base = os.path.splitext(a.video)[0]
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav")
        extract_audio(a.video, a.start, a.end, wav)
        model, dev = load_model(a.model)
        print(f"transcribing on {dev}...", file=sys.stderr)
        import wave
        import numpy as np
        with wave.open(wav) as wf:  # pass samples directly (avoids PyAV version issues)
            audio = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768.0
        segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True, vad_filter=True)
        words, lines = [], []
        for seg in segs:
            lines.append(f"[{fmt(seg.start + a.start)}] {seg.text.strip()}")
            for w in seg.words or []:
                words.append({"s": round(w.start + a.start, 3), "e": round(w.end + a.start, 3), "w": w.word.strip()})
            print(lines[-1], file=sys.stderr)

    with open(base + ".words.json", "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False)
    with open(base + ".transcript.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{len(words)} words -> {base}.words.json")


if __name__ == "__main__":
    main()
