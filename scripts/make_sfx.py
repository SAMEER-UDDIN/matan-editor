"""Make the low-key Style 1 sound effects from scratch (no samples): python scripts/make_sfx.py"""
import os
import wave

import numpy as np

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "sfx")
rng = np.random.default_rng(1)


def t(d):
    return np.arange(int(SR * d)) / SR


def noise(d, lo, hi):
    n = int(SR * d)
    f = np.fft.rfft(rng.standard_normal(n))
    fr = np.fft.rfftfreq(n, 1 / SR)
    f[(fr < lo) | (fr > hi)] = 0
    x = np.fft.irfft(f, n)
    return x / np.abs(x).max()


def save(name, x, peak=0.8):
    x = x / np.abs(x).max() * peak
    k = int(SR * .004)
    x[-k:] *= np.linspace(1, 0, k)
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


# boom: deep thud for a hard punchline
x = t(1.1)
save("boom", np.sin(2 * np.pi * (45 * x + 9 * (1 - np.exp(-x * 18)))) * np.exp(-x * 4.2) + .25 * noise(1.1, 40, 900) * np.exp(-x * 40))
# shutter: phone camera, two clicks
x = t(.22)
save("shutter", noise(.22, 1500, 9000) * (np.exp(-x * 90) + .8 * np.where(x > .085, np.exp(-(x - .085) * 80), 0)))
# bell: church bell
x = t(2.2)
save("bell", sum(a * np.sin(2 * np.pi * 220 * r * x) * np.exp(-x * d) for r, a, d in
                 [(.5, .7, 1.2), (1, 1, 1.6), (1.19, .7, 2), (1.5, .5, 2.4), (2, .6, 2.8), (2.74, .3, 4), (3.76, .2, 6)]))
# powerdown: energy being drained
x = t(1.3)
f = 620 * np.exp(-x * 1.7) + 50
save("powerdown", np.tanh(1.5 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (1 - x / 1.3) ** .7)
# whoosh: cut zoom
x = t(.35)
save("whoosh", noise(.35, 300, 4000) * np.sin(np.pi * x / .35) ** 3)
# ding: small green-blink chime
x = t(.7)
save("ding", (np.sin(2 * np.pi * 1318 * x) + .5 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 7))
# crickets: awkward silence
x = t(1.6)
save("crickets", np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 27 * x) > 0) * np.clip(np.sin(2 * np.pi * 1.9 * x) * 3, 0, 1))
# sadpiano: slow falling notes for a fake emotional moment
x = t(3.4)
save("sadpiano", sum(np.where(x >= at, sum(a * np.sin(2 * np.pi * f * h * (x - at)) for h, a in [(1, 1), (2, .4), (3, .15)])
                              * np.exp(-np.maximum(x - at, 0) * 1.8) * np.clip((x - at) * 200, 0, 1), 0)
                     for at, f in [(0, 220), (0, 440), (.75, 392), (1.5, 349.2), (1.5, 174.6), (2.25, 329.6)]))
