"""Render a Style 1 short (STYLE.md, "Style 1"): slow zooms, cut zooms, blinks, bottom overlays.

Usage: python scripts/render_style1.py plans/<name>.json [--preview]

Plan (JSON), all "in"/"out" are SOURCE seconds; everything else is by shot or OUTPUT time:
{
  "source": "raw/x.mp4", "output": "exports/x.mp4",
  "shots": [
    {"in": 1.0, "out": 2.5, "x": 0.35, "y": 0.2, "zoom": 1.2, "to": 1.35,   # x,y = face centre; "to" = slow zoom
     "flash": true, "mute": false, "gain": 1.0,
     "blink": [["red", 0.3]],                                    # seconds from the start of the shot
     "sfx": [["boom", 0.0, 0.6]],                                # file in assets/sfx, seconds from shot start, volume
     "cap": [[0.0, 0.5, "white", "what was the"], ...],          # seconds from the start of the shot
     "bottom": {"still": 2259.05, "box": [0.58, 0.15, 1.0, 0.81], "to": 1.1}   # frozen source frame, OR
     "bottom": {"image": "assets/overlays/x.png"}                                 # a picture, OR
     "bottom": {"battery": [100, 1], "label": "Fousey's energy"}}
  ]
}
With "bottom" the footage fills the top half and the overlay the bottom half, caption on the seam.
"""
import argparse
import json
import os
import subprocess
from collections import deque
from concurrent.futures import ThreadPoolExecutor

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COL = {"white": "&HFFFFFF&", "yellow": "&H2AD8FF&", "green": "&H4DF05A&", "red": "&H3A3AFF&"}
TINT = {"green": (.15, 1.0, .10), "red": (1.0, .08, .08)}  # RGB
BLINK = .42      # full colour in one frame, then an even fade
EYE = .36        # where the face centre sits in the frame (share of its height)


def warp(img, w, h, x, y, zoom, eye=EYE):
    sh, sw = img.shape[:2]
    k = max(w / sw, h / sh) * zoom
    left = min(max(x * sw - w / k / 2, 0), sw - w / k)
    top = min(max(y * sh - eye * h / k, 0), sh - h / k)
    return cv2.warpAffine(img, np.float32([[k, 0, -left * k], [0, k, -top * k]]), (w, h),
                          flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def sharpen(im):
    return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2), -.35, 0)


def battery(w, h, pct):
    im = np.full((h, w, 3), (24, 20, 20), np.uint8)
    col = (70, 220, 90) if pct > 50 else (40, 190, 250) if pct > 20 else (50, 50, 240)
    x0, y0, x1, y1 = 190, 330, 850, 640
    cv2.rectangle(im, (x0, y0), (x1, y1), (240, 240, 240), 18, cv2.LINE_AA)
    cv2.rectangle(im, (x1 + 14, y0 + 95), (x1 + 50, y1 - 95), (240, 240, 240), -1)
    cv2.rectangle(im, (x0 + 28, y0 + 28), (x0 + 28 + int((x1 - x0 - 56) * pct / 100), y1 - 28), col, -1)
    return im


def frame_at(src, t):
    c = cv2.VideoCapture(src)
    c.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, im = c.read()
    assert ok, t
    return im


def ass_t(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    os.chdir(ROOT)
    plan = json.load(open(a.plan, encoding="utf-8-sig"))
    src, out, shots = plan["source"], plan["output"], plan["shots"]
    base = os.path.splitext(out)[0]
    pos = 0
    for s in shots:  # whole frames, so picture and sound stay in step
        s["n"] = max(1, round((s["out"] - s["in"]) * FPS))
        s["t0"] = pos / FPS
        pos += s["n"]
    total = pos / FPS

    ev = []
    for s in shots:
        for c0, c1, col, txt in s.get("cap", []):
            b, e = s["t0"] + c0, min(s["t0"] + c1, s["t0"] + s["n"] / FPS)
            ev.append(f"Dialogue: 0,{ass_t(b)},{ass_t(e)},C,,0,0,0,,{{\\pos(540,960)\\1c{COL[col]}\\fad(50,0)"
                      f"\\fscx88\\fscy88\\t(0,80,\\fscx100\\fscy100)}}{txt}")
        bat = (s.get("bottom") or {}).get("battery")
        if bat:  # label and falling percentage, in the caption font
            d, n = s["n"] / FPS, 12
            ev.append(f"Dialogue: 0,{ass_t(s['t0'])},{ass_t(s['t0'] + d)},C,,0,0,0,,{{\\pos(540,1165)\\fs84}}{s['bottom'].get('label', '')}")
            for j in range(n):
                pct = bat[0] + (bat[1] - bat[0]) * min(1, j / (n - 1) * 1.15)
                ev.append(f"Dialogue: 0,{ass_t(s['t0'] + d * j / n)},{ass_t(s['t0'] + d * (j + 1) / n)},C,,0,0,0,,"
                          f"{{\\pos(540,1745)\\fs130\\1c{COL['green' if pct > 50 else 'yellow' if pct > 20 else 'red']}}}{pct:.0f}%")
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
            "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
            "MarginR, MarginV, Encoding\nStyle: C,Poppins Black,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,"
            "-1,0,1,8,4,5,20,20,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    open(base + ".ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")

    # sound: every shot's own audio with tiny fades, plus the effects
    ins, fl, labs = [], [], []
    for i, s in enumerate(shots):
        d = s["n"] / FPS
        ins += ["-ss", f"{s['in']:.4f}", "-t", f"{d:.4f}", "-i", src]
        g = 0 if s.get("mute") else s.get("gain", 1.0)
        fl.append(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},apad,atrim=0:{d:.4f},"
                  f"afade=t=in:d=0.012,afade=t=out:st={d-.012:.4f}:d=0.012,asetpts=PTS-STARTPTS[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=0:a=1,"
              "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2[voice]")
    k = len(shots) + 1
    for s in shots:
        for name, at, vol in s.get("sfx", []):
            ins += ["-i", f"assets/sfx/{name}.wav"]
            fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},"
                      f"adelay={int(max(0, s['t0'] + at) * 1000)}:all=1[x{k}]")
            labs.append(f"[x{k}]")
            k += 1
    fl.append("[voice]" + "".join(labs) + f"amix=inputs={len(labs)+1}:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    esc = lambda p: p.replace("\\", "/").replace(":", "\\:")
    fl.append(f"[0:v]subtitles='{esc(base + '.ass')}':fontsdir='{esc('assets/fonts')}'[vout]")
    open(base + ".filter.txt", "w", encoding="utf-8").write(";\n".join(fl))
    q = ["-preset", "veryfast", "-crf", "24"] if a.preview else ["-preset", "medium", "-crf", "17"]
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", *ins, "-/filter_complex", base + ".filter.txt", "-map", "[vout]", "-map", "[aout]",
                           "-c:v", "libx264", *q, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.4f}",
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    pool = ThreadPoolExecutor(8)
    cap = cv2.VideoCapture(src)
    sfps = cap.get(cv2.CAP_PROP_FPS)
    for s in shots:
        bot = s.get("bottom")
        still = None
        if bot and "still" in bot:
            still = frame_at(src, bot["still"])
        elif bot and "image" in bot:
            still = cv2.imread(bot["image"])
        if still is not None:
            h0, w0 = still.shape[:2]
            b = bot.get("box", [0, 0, 1, 1])
            still = still[int(b[1] * h0):int(b[3] * h0), int(b[0] * w0):int(b[2] * w0)]
        cap.set(cv2.CAP_PROP_POS_FRAMES, round(s["in"] * sfps))

        def draw(im, f, s=s, bot=bot, still=still):
            p = f / max(1, s["n"] - 1)
            z = s["zoom"] + (s.get("to", s["zoom"]) - s["zoom"]) * p
            hh = H // 2 if bot else H
            fr = warp(im, W, hh, s["x"], s["y"], z, s.get("eye", EYE))
            if bot:
                if "battery" in bot:
                    b0, b1 = bot["battery"]
                    low = battery(W, H // 2, b0 + (b1 - b0) * min(1, p * 1.15))
                else:
                    low = warp(still, W, H // 2, .5, .5, 1 + (bot.get("to", 1.08) - 1) * p, .5)
                fr = np.vstack([fr, low])
            fr = sharpen(fr)
            t = f / FPS
            for col, at in s.get("blink", []):
                m = 1 - (t - at) / BLINK
                if t >= at - 1e-6 and m > 0:
                    lum = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None] * 1.05
                    fr = np.clip(fr * (1 - m) + lum * np.float32(TINT[col][::-1]) * m, 0, 255).astype(np.uint8)
            if s.get("flash"):
                m = 1 - t / .4
                if m > 0:
                    fr = np.clip(fr * (1 - m) + 255 * m, 0, 255).astype(np.uint8)
            return fr

        def frames():
            done, im = -1, None
            for f in range(s["n"]):
                while done < int(f * sfps / FPS):
                    ok, new = cap.read()
                    im = new if ok else im
                    done += 1
                yield im, f
        jobs = deque()
        for im, f in frames():
            jobs.append(pool.submit(draw, im, f))
            if len(jobs) >= 16:
                ff.stdin.write(jobs.popleft().result().tobytes())
        while jobs:
            ff.stdin.write(jobs.popleft().result().tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    print(f"done: {out} ({total:.1f} s, {len(shots)} shots)")


if __name__ == "__main__":
    main()
