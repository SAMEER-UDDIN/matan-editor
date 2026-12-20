"""Render a Short from an edit plan, in the house style (see STYLE.md).

Usage:
    python scripts/render.py plans/<name>.json [--preview]

The plan (JSON) says which pieces of the source to keep and how to frame them. All
times in the plan are SOURCE times, except effects/tags which may use "at_src" (source
time, recommended) or "at" (output time).

{
  "source": "raw/video.mp4",
  "output": "exports/name.mp4",
  "words": "raw/video.words.json",          # from scripts/transcribe.py
  "speakers": {"A": "white", "B": "yellow"},  # colour per speaker (white/yellow/purple/red)
  "default_speaker": "A",
  "speaker_ranges": [[12.0, 15.5, "B"]],      # optional: source-time ranges spoken by someone else
  "segments": [
    {"in": 101.2, "out": 102.9, "layout": "full", "cx": 0.30, "cy": 0.5, "zoom": 1.0},
    {"in": 102.9, "out": 104.0, "layout": "full", "cx": 0.30, "zoom": 1.6},     # punch-in
    {"in": 104.0, "out": 106.0, "layout": "wide", "fit": 0.32, "fy": 0.5},       # whole 16:9 frame + blur fill
    {"in": 106.0, "out": 108.0, "layout": "split",
       "top": {"cx": 0.25, "zoom": 1.0}, "bottom": {"cx": 0.75, "zoom": 1.0}}    # two crops stacked
  ],
  "tags":    [{"at_src": 103.0, "dur": 1.0, "text": "*LAUGHING*", "color": "white"}],
  "effects": [{"type": "flash", "at_src": 104.0},
              {"type": "pulse", "at_src": 105.2, "color": "green"}],   # green | red
  "censor": true,
  "max_words": 2                               # 1 or 2 words per caption
}

cx/cy = where the crop is centred in the source (0..1). zoom 1.0 = fill the frame,
higher = punch-in. "fit" for wide = share of the 1920 px height the picture covers
(0.32 shows the whole 16:9 frame; larger values crop the sides).
"""
import argparse
import json
import os
import re
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")

COLORS = {  # ASS colours are &HAABBGGRR
    "white": "&H00FFFFFF",
    "yellow": "&H0000F2FF",   # #FFF200
    "purple": "&H00FF4CD9",   # #D94CFF
    "red": "&H002A2AFF",      # #FF2A2A
}
PULSE = {"green": "0x39FF14", "red": "0xFF1E1E"}

BAD = {"fuck": "f*ck", "fucking": "f*cking", "fucked": "f*cked", "shit": "sh*t", "bitch": "b*tch",
       "pussy": "p*ssy", "dick": "d*ck", "ass": "a*s", "asshole": "a*shole",
       "nigga": "n*gga", "niggas": "n*ggas", "motherfucker": "motherf*cker", "bullshit": "bullsh*t"}


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height", "-of", "json", path], capture_output=True, text=True, check=True)
    s = json.loads(out.stdout)["streams"][0]
    return s["width"], s["height"]


def ev(x):
    return f"{x:.4f}"


def crop_chain(sw, sh, ow, oh, cx, cy, zoom):
    """Scale the source so it covers ow x oh (times zoom), then crop around (cx, cy)."""
    k = max(ow / sw, oh / sh) * zoom
    nw, nh = int(round(sw * k / 2) * 2), int(round(sh * k / 2) * 2)
    x = min(max(int(cx * nw - ow / 2), 0), nw - ow)
    y = min(max(int(cy * nh - oh / 2), 0), nh - oh)
    return f"scale={nw}:{nh},crop={ow}:{oh}:{x}:{y}"


def seg_filter(i, seg, sw, sh):
    """Return filter text that turns input [i:v] into [v{i}] (1080x1920, 30 fps)."""
    lay = seg.get("layout", "full")
    tail = f"fps={FPS},setsar=1,format=yuv420p"
    if lay == "full":
        return f"[{i}:v]{crop_chain(sw, sh, W, H, seg.get('cx', .5), seg.get('cy', .5), seg.get('zoom', 1.0))},{tail}[v{i}]"
    if lay == "wide":
        fit = seg.get("fit", 0.32)
        fh = int(H * fit / 2) * 2
        fw = W
        fg = crop_chain(sw, sh, fw, fh, seg.get("cx", .5), seg.get("cy", .5), 1.0)
        y = int((H - fh) * seg.get("fy", 0.5))
        bg = crop_chain(sw, sh, W, H, .5, .5, 1.15)
        return (f"[{i}:v]split[a{i}][b{i}];[a{i}]{bg},boxblur=40:2,eq=brightness=-0.05[bg{i}];"
                f"[b{i}]{fg}[fg{i}];[bg{i}][fg{i}]overlay=0:{y},{tail}[v{i}]")
    if lay == "split":
        t, b = seg.get("top", {}), seg.get("bottom", {})
        return (f"[{i}:v]split[a{i}][b{i}];"
                f"[a{i}]{crop_chain(sw, sh, W, H // 2, t.get('cx', .5), t.get('cy', .5), t.get('zoom', 1.0))}[t{i}];"
                f"[b{i}]{crop_chain(sw, sh, W, H // 2, b.get('cx', .5), b.get('cy', .5), b.get('zoom', 1.0))}[u{i}];"
                f"[t{i}][u{i}]vstack,{tail}[v{i}]")
    raise ValueError(f"unknown layout {lay}")


def src_to_out(segs):
    offs, o = [], 0.0
    for s in segs:
        offs.append(o)
        o += s["out"] - s["in"]

    def f(t):
        for s, off in zip(segs, offs):
            if s["in"] <= t < s["out"]:
                return off + t - s["in"]
        return None
    return f, o


def clean_word(w, censor):
    w = w.strip()
    core = re.sub(r"[^\w'*-]", "", w).lower()
    if censor and core in BAD and BAD[core]:
        w = re.sub(re.escape(core), BAD[core], w, flags=re.I)
    return w.upper().replace(",", "").replace(".", "") if w not in ("?", "!") else w


def speaker_at(plan, t):
    for a, b, spk in plan.get("speaker_ranges", []):
        if a <= t < b:
            return spk
    return plan.get("default_speaker", "A")


def ass_time(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def build_ass(plan, words, to_out, total):
    speakers = plan.get("speakers", {"A": "white"})
    censor = plan.get("censor", True)
    maxw = plan.get("max_words", 2)
    kept = []
    for w in words:
        m = (w["s"] + w["e"]) / 2
        o = to_out(m)
        if o is None:
            continue
        s = to_out(w["s"])
        e = to_out(w["e"]) if to_out(w["e"]) is not None else o + 0.15
        s = s if s is not None else o - 0.1
        txt = clean_word(w["w"], censor)
        if not txt:
            continue
        kept.append({"s": s, "e": e, "t": txt, "spk": speaker_at(plan, m)})
    kept.sort(key=lambda k: k["s"])

    # group: pair up very short words (<=3 letters) said back to back by the same person
    caps, i = [], 0
    while i < len(kept):
        g = [kept[i]]
        if maxw >= 2 and i + 1 < len(kept):
            n = kept[i + 1]
            if (len(g[0]["t"]) <= 3 and len(n["t"]) <= 8 and not g[0]["t"][-1] in "?!." and n["spk"] == g[0]["spk"]
                    and n["s"] - g[0]["e"] < 0.12 and n["e"] - g[0]["s"] < 0.6):
                g.append(n)
        caps.append({"s": g[0]["s"], "e": g[-1]["e"], "t": " ".join(x["t"] for x in g), "spk": g[0]["spk"]})
        i += len(g)

    # each caption stays until the next one starts (no flicker), unless there's a long pause
    for j, c in enumerate(caps):
        nxt = caps[j + 1]["s"] if j + 1 < len(caps) else total
        c["end"] = nxt if nxt - c["e"] < 0.6 else c["e"] + 0.25
        c["s"] = max(c["s"], caps[j - 1]["end"] if j else 0)

    # caption y by layout at that moment
    def cap_y(t):
        off = 0.0
        for s in plan["segments"]:
            d = s["out"] - s["in"]
            if off <= t < off + d:
                if s.get("layout") == "wide" and s.get("cap_top", False):
                    return int(H * 0.19)
                return H // 2
            off += d
        return H // 2

    # a sound/action tag replaces the spoken captions while it is on screen
    windows = []
    for tg in plan.get("tags", []):
        at = tg["at"] if "at" in tg else to_out(tg["at_src"])
        if at is not None:
            windows.append((at, at + tg.get("dur", 1.0)))
    kept_caps = []
    for c in caps:
        for a0, a1 in windows:
            if c["s"] < a1 and c["end"] > a0:
                if c["s"] < a0:
                    c["end"] = a0
                elif c["end"] > a1:
                    c["s"] = a1
                else:
                    c["end"] = c["s"]
        if c["end"] - c["s"] > 0.04:
            kept_caps.append(c)
    caps = kept_caps

    lines = []
    for c in caps:
        col = COLORS.get(speakers.get(c["spk"], "white"), COLORS["white"])
        lines.append(f"Dialogue: 0,{ass_time(c['s'])},{ass_time(c['end'])},Cap,,0,0,0,,"
                     f"{{\\pos(540,{cap_y(c['s'])})\\c{col}}}{c['t']}")
    for tg in plan.get("tags", []):
        at = tg["at"] if "at" in tg else to_out(tg["at_src"])
        if at is None:
            continue
        col = COLORS.get(tg.get("color", "white"))
        lines.append(f"Dialogue: 1,{ass_time(at)},{ass_time(at + tg.get('dur', 1.0))},Cap,,0,0,0,,"
                     f"{{\\pos(540,{cap_y(at)})\\c{col}}}{tg['text'].upper()}")

    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Bebas Neue,{plan.get('font_size', 115)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,9,10,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    return head + "\n".join(lines) + "\n", caps


def detect_face(src, t0, t1, hint_x, sw, sh):
    """Find the face nearest hint_x (0..1) in a few frames of [t0, t1]. Returns (fx, fy, fh) normalised, or None."""
    import cv2
    casc = [cv2.CascadeClassifier(cv2.data.haarcascades + n)
            for n in ("haarcascade_frontalface_default.xml", "haarcascade_profileface.xml")]
    hits = []
    for t in (t0 + (t1 - t0) * f for f in (0.2, 0.5, 0.8)):
        out = subprocess.run(["ffmpeg", "-v", "error", "-ss", ev(t), "-i", src, "-frames:v", "1",
                              "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
        import numpy as np
        img = cv2.imdecode(np.frombuffer(out, np.uint8), cv2.IMREAD_GRAYSCALE)
        faces = []
        for c in casc:
            for flip in (False, True):
                g = cv2.flip(img, 1) if flip else img
                for (x, y, w, h) in c.detectMultiScale(g, 1.1, 6, minSize=(int(sh * .05), int(sh * .05))):
                    if flip:
                        x = img.shape[1] - x - w
                    faces.append(((x + w / 2) / sw, (y + h / 2) / sh, h / sh))
        if faces:
            hits.append(min(faces, key=lambda f: abs(f[0] - hint_x)))
    if not hits:
        return None
    hits.sort(key=lambda f: f[0])
    return hits[len(hits) // 2]


def autoframe(plan, src, sw, sh):
    """Segments with "face": <x hint> get cx/cy so that face is centred, eyes about 1/3 down the frame."""
    cache_path = os.path.splitext(plan["output"])[0] + ".faces.json"
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}
    for s in plan["segments"]:
        targets = [s] if "face" in s else []
        targets += [s[k] for k in ("top", "bottom") if isinstance(s.get(k), dict) and "face" in s[k]]
        for tg in targets:
            key = f"{s['in']:.2f}-{s['out']:.2f}-{tg['face']}"
            if key not in cache:
                cache[key] = detect_face(src, s["in"], s["out"], tg["face"], sw, sh)
            f = cache[key]
            if not f:
                print(f"no face found {key}, keeping hint", file=sys.stderr)
                tg.setdefault("cx", tg["face"])
                continue
            fx, fy, fh = f
            z = tg.get("zoom", 1.0)
            out_h = 1.0 if tg is s else 0.5      # share of the frame this crop fills
            k = max((W / sw), (H * out_h / sh)) * z
            crop_h = H * out_h / k / sh           # crop height as share of source height
            tg["cx"] = fx
            tg["cy"] = fy - tg.get("eye", 0.34) * crop_h + crop_h / 2
            tg["cy"] = min(max(tg["cy"], 0), 1)
            print(f"face {key}: x={fx:.3f} y={fy:.3f} -> cx={tg['cx']:.3f} cy={tg['cy']:.3f}", file=sys.stderr)
    json.dump(cache, open(cache_path, "w"))


def tint_matrix(rgb, amount, gain=1.15):
    """colorchannelmixer args blending the picture toward a one-colour (duotone) version of itself."""
    a = 1 - amount
    lum = (.299, .587, .114)
    rows = []
    for ch, c in zip("rgb", rgb):
        for src_ch, l in zip("rgb", lum):
            v = amount * c * gain * l + (a if ch == src_ch else 0)
            rows.append(f"{ch}{src_ch}={v:.3f}")
    return ":".join(rows)


TINTS = {"green": (0.45, 1.0, 0.30), "red": (1.0, 0.28, 0.28), "purple": (0.78, 0.35, 1.0)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--preview", action="store_true", help="fast low-quality encode")
    a = ap.parse_args()
    os.chdir(ROOT)
    plan = json.load(open(a.plan, encoding="utf-8-sig"))
    segs = plan["segments"]
    src = plan["source"]
    sw, sh = probe(src)
    autoframe(plan, src, sw, sh)
    words = json.load(open(plan["words"], encoding="utf-8")) if plan.get("words") else []
    to_out, total = src_to_out(segs)

    ass, caps = build_ass(plan, words, to_out, total)
    ass_path = os.path.splitext(plan["output"])[0] + ".ass"
    os.makedirs(os.path.dirname(ass_path), exist_ok=True)
    open(ass_path, "w", encoding="utf-8").write(ass)

    cmd = ["ffmpeg", "-y", "-v", "error", "-stats"]
    for s in segs:
        cmd += ["-ss", ev(s["in"]), "-t", ev(s["out"] - s["in"]), "-i", src]
    fl = [seg_filter(i, s, sw, sh) for i, s in enumerate(segs)]
    for i in range(len(segs)):
        fl.append(f"[{i}:a]aresample=48000,asetpts=PTS-STARTPTS[a{i}]")
    fl.append("".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[vc][ac]")

    cur = "vc"
    for k, fx in enumerate(plan.get("effects", [])):
        at = fx["at"] if "at" in fx else to_out(fx["at_src"])
        if at is None:
            continue
        if fx["type"] == "flash":
            fl.append(f"color=white:s={W}x{H}:r={FPS}:d=0.25,format=rgba,fade=t=out:st=0.06:d=0.18:alpha=1,"
                      f"setpts=PTS+{ev(at)}/TB[fx{k}]")
            fl.append(f"[{cur}][fx{k}]overlay=0:0:eof_action=pass[e{k}]")
        elif fx["type"] == "pulse":  # one-colour tint: 0.07 s in, hold, 0.2 s out
            rgb = TINTS.get(fx.get("color", "green"), TINTS["green"])
            hold = fx.get("dur", 0.45)
            s = fx.get("strength", 0.92)
            fl.append(f"[{cur}]colorchannelmixer={tint_matrix(rgb, s)}:enable='between(t,{ev(at + .07)},{ev(at + .07 + hold)})',"
                      f"colorchannelmixer={tint_matrix(rgb, s * .5)}:enable='between(t,{ev(at)},{ev(at + .07)})"
                      f"+between(t,{ev(at + .07 + hold)},{ev(at + .27 + hold)})'[e{k}]")
        else:
            continue
        cur = f"e{k}"

    # sound effects: any effect can carry "sfx": "assets/sfx/<file>" (played at its time)
    sfx_labels, n_in = [], len(segs)
    for fx in plan.get("effects", []):
        if not fx.get("sfx"):
            continue
        at = fx["at"] if "at" in fx else to_out(fx["at_src"])
        if at is None:
            continue
        at += fx.get("sfx_offset", 0.0)
        cmd += ["-i", fx["sfx"]]
        lab = f"s{n_in}"
        fl.append(f"[{n_in}:a]aresample=48000,aformat=channel_layouts=stereo,volume={fx.get('sfx_vol', 0.7)},"
                  f"adelay={int(max(at, 0) * 1000)}:all=1[{lab}]")
        sfx_labels.append(lab)
        n_in += 1

    ass_ff = ass_path.replace("\\", "/").replace(":", "\\:")
    fonts_ff = FONTS.replace("\\", "/").replace(":", "\\:")
    fl.append(f"[{cur}]subtitles='{ass_ff}':fontsdir='{fonts_ff}'[vout]")
    if sfx_labels:  # duck nothing, just layer the effects on the dialogue
        fl.append("[ac]aformat=channel_layouts=stereo[acs]")
        fl.append("[acs]" + "".join(f"[{l}]" for l in sfx_labels) +
                  f"amix=inputs={len(sfx_labels) + 1}:duration=first:normalize=0[amx]")
        fl.append("[amx]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    else:
        fl.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")

    graph_path = os.path.splitext(plan["output"])[0] + ".filter.txt"
    open(graph_path, "w", encoding="utf-8").write(";\n".join(fl))
    q = ["-preset", "veryfast", "-crf", "26"] if a.preview else ["-preset", "slow", "-crf", "18"]
    cmd += ["-/filter_complex", graph_path, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", *q, "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", plan["output"]]
    subprocess.run(cmd, check=True)
    print(f"done: {plan['output']}  ({total:.1f} s, {len(segs)} shots, {len(caps)} captions)")


if __name__ == "__main__":
    main()
