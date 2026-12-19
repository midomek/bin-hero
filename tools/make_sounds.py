"""Generates the game's sound effects as small WAV files (no external assets).

Run: python tools/make_sounds.py
"""
import math
import os
import struct
import wave

RATE = 22050
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "sounds")


def tone(freq, dur, vol=0.35, shape="sine", slide=0.0):
    n = int(RATE * dur)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / RATE
        f = freq + slide * (i / n)
        phase += 2 * math.pi * f / RATE
        if shape == "square":
            s = 1.0 if math.sin(phase) >= 0 else -1.0
            s *= 0.5
        elif shape == "tri":
            s = 2 / math.pi * math.asin(math.sin(phase))
        else:
            s = math.sin(phase)
        # short attack, exponential decay
        env = min(1.0, t / 0.005) * math.exp(-4.0 * t / dur)
        out.append(s * env * vol)
    return out


def silence(dur):
    return [0.0] * int(RATE * dur)


def write(name, samples):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s)) * 32000)) for s in samples))
    print("wrote", path)


write("ok.wav", tone(660, 0.07, shape="tri") + tone(990, 0.12, shape="tri"))
write("trap.wav", tone(784, 0.06, shape="tri") + tone(988, 0.06, shape="tri") + tone(1319, 0.18, shape="tri"))
write("bad.wav", tone(180, 0.28, vol=0.3, shape="square", slide=-60))
write("click.wav", tone(1200, 0.03, vol=0.2))
write("over.wav", tone(523, 0.12) + tone(392, 0.12) + tone(262, 0.3))
