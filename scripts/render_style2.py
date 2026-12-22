"""Render a Style 2 short (STYLE.md, "Style 2"): headline on top, video in a rounded box on black.

Usage: python scripts/render_style2.py plans/<name>.json [--preview]

The plan is the same as for render_style1.py ("in"/"out" in SOURCE seconds, captions from the shot's start) plus
  "title": ["He {yellow}Just Wanted", "{red}One Photo"]     one or two lines; {colour} holds until the next {colour}
Each shot takes x, y (face centre), zoom, optional "to", "eye", "mute", "gain", "tail", "sfx" and "cap".
Zoom 1 shows the full height of the source. Leave "to" out: this style has no moving zooms.
There are no blinks, flashes or bottom overlays here; the plan stops if one is left in.
"""
import argparse
import json
import os
import re
import subprocess

import cv2
import numpy as np

from render_style1 import FPS, H, ROOT, W, ass_t, camera_range, sharpen, timeline, warp

X0, Y0, BW, BH, R = 68, 485, 944, 950, 55          # the box, measured on dv_Tt_iIqAY
CAP = {"yellow": "&H14FAFD&", "green": "&H26E80D&", "red": "&H0405F9&", "white": "&HFFFFFF&"}
TITLE = {"white": "&HFFFFFF&", "yellow": "&H0FCDF9&", "red": "&H1B1FF1&"}
LINES = {1: [345], 2: [306, 382]}                  # centre height of each title line
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
YCbCr Matrix: None
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Poppins Black,128,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,20,20,0,1
Style: C,Poppins Black,110,&H00FFFFFF,&H00FFFFFF,&H00000000,&H50000000,0,0,0,0,100,100,0,0,1,6,3,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def box_mask():
    big = np.zeros((BH * 4, BW * 4), np.uint8)
    r, w, h = R * 4, BW * 4, BH * 4
    cv2.rectangle(big, (r, 0), (w - r, h), 255, -1)
    cv2.rectangle(big, (0, r), (w, h - r), 255, -1)
    for c in ((r, r), (w - r, r), (r, h - r), (w - r, h - r)):
        cv2.circle(big, c, r, 255, -1)
    return cv2.resize(big, (BW, BH), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    os.chdir(ROOT)
    plan = json.load(open(a.plan, encoding="utf-8-sig"))
    src, out, shots, title = plan["source"], plan["output"], plan["shots"], plan["title"]
    for s in shots:
        extra = {"blink", "flash", "bottom", "pic"} & set(s)
        if extra:
            raise SystemExit(f"shot {s['in']}: {', '.join(sorted(extra))} is not part of Style 2")
    base = os.path.splitext(out)[0]
    total = timeline(shots) / FPS

    ev = []
    for y, line in zip(LINES[len(title)], title):
        txt = re.sub(r"\{(\w+)\}", lambda m: "{\\1c" + TITLE[m[1]] + "}", line)
        ev.append(f"Dialogue: 0,{ass_t(0)},{ass_t(total + 1)},T,,0,0,0,,{{\\pos(540,{y})}}{txt}")
    for s in shots:
        for c0, c1, col, txt in s.get("cap", []):
            b, e = (max(0, s["t0"] + min(round(c * FPS), s["n"]) / FPS - .015) for c in (c0, c1))
            ev.append(f"Dialogue: 1,{ass_t(b)},{ass_t(e)},C,,0,0,0,,{{\\pos(540,962)\\1c{CAP[col]}}}{txt}")
    open(base + ".ass", "w", encoding="utf-8").write(HEAD + "\n".join(ev) + "\n")

    # sound: same treatment as Style 1, one unbroken piece per run of shots that follow on in the source
    ins, fl, segs, labs = [], [], [], []
    for s in shots:
        if s["join"]:
            segs[-1][1] += s["n"] / FPS
            segs[-1][2] = s
        elif not s.get("mute"):
            segs.append([s, s["n"] / FPS, s])
    for i, (s, d, last) in enumerate(segs):
        tail = last.get("tail", .06)
        d += tail
        ins += ["-ss", f"{s['in']:.4f}", "-t", f"{d:.4f}", "-i", src]
        fl.append(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={s.get('gain', 1.0)},atrim=0:{d:.4f},"
                  f"afade=t=in:d=0.015,afade=t=out:st={d-tail-.02:.4f}:d={tail+.02:.4f},asetpts=PTS-STARTPTS,"
                  f"adelay={round(s['t0'] * 48000)}S:all=1[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(segs))) + f"amix=inputs={len(segs)}:duration=longest:normalize=0,"
              f"apad=whole_dur={total:.4f},atrim=0:{total:.4f},"
              "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2[voice]")
    k = len(segs) + 1
    for s in shots:
        for name, at, vol in s.get("sfx", []):
            ins += ["-i", f"assets/sfx/{name}.wav"]
            fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},"
                      f"adelay={int(max(0, s['t0'] + at) * 1000)}:all=1[x{k}]")
            labs.append(f"[x{k}]")
            k += 1
    fl.append("[voice]" + "".join(labs) + f"amix=inputs={len(labs)+1}:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    fl.append(f"[0:v]subtitles='{base}.ass':fontsdir='assets/fonts'[vout]")
    open(base + ".filter.txt", "w", encoding="utf-8").write(";\n".join(fl))
    q = ["-preset", "veryfast", "-crf", "24"] if a.preview else ["-preset", "medium", "-crf", "17"]
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", *ins, "-/filter_complex", base + ".filter.txt", "-map", "[vout]", "-map", "[aout]",
                           "-c:v", "libx264", *q, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.4f}",
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    mask = box_mask()
    cap = cv2.VideoCapture(src)
    sfps = cap.get(cv2.CAP_PROP_FPS)
    for s in shots:
        lo, hi = camera_range(src, s, sfps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, round(s["in"] * sfps))
        done, im = -1, None
        for f in range(s["n"]):
            while done < min(max(int(f * sfps / FPS), lo), hi):
                ok, new = cap.read()
                im = new if ok else im
                done += 1
            z = s["zoom"] + (s.get("to", s["zoom"]) - s["zoom"]) * f / max(1, s["n"] - 1)
            box = sharpen(warp(im, BW, BH, s["x"], s["y"], z, s.get("eye", .30)))
            fr = np.zeros((H, W, 3), np.uint8)
            fr[Y0:Y0 + BH, X0:X0 + BW] = box * mask
            ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    print(f"done: {out} ({total:.1f} s, {len(shots)} shots)")


if __name__ == "__main__":
    main()
