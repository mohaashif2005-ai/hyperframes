#!/usr/bin/env python3
"""Generate the music beds + treated assets for the 16 style videos.
Original synthesized audio (no copyrighted material). Deterministic."""
import math, os, random, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(ROOT, "assets", "audio")
IMAGES = os.path.join(ROOT, "assets", "images")
SR = 44100
DUR = 24.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)

def harm(freq, amp=1.0, decay_harmonics=0.35, phase=0.0):
    out = np.zeros(N)
    for k in range(1, 6):
        out += amp * (decay_harmonics ** (k - 1)) * np.sin(2 * np.pi * freq * k * t + phase * k)
    return out

def env_attack_release(start, dur, attack=0.4, release=0.8):
    e = np.zeros(N)
    i0, i1 = int(start * SR), int(min(N, (start + dur) * SR))
    seg = np.ones(i1 - i0)
    a = int(attack * SR)
    r = int(release * SR)
    if a > 0:
        seg[:a] = np.linspace(0, 1, a)
    if r > 0 and i1 - i0 > r:
        seg[-r:] = np.linspace(1, 0, r)
    e[i0:i1] = seg
    return e

def pad(freqs, amp=0.16, trem_hz=0.07, trem_depth=0.25):
    out = np.zeros(N)
    for f in freqs:
        for det in (-1.5, 1.5):
            out += harm(f * (1 + det / 1200), amp / len(freqs) / 2, 0.25)
    trem = 1 - trem_depth + trem_depth * np.sin(2 * np.pi * trem_hz * t)
    return out * trem

def pluck(freq, start, dur=0.9, amp=0.22):
    out = np.zeros(N)
    i0 = int(start * SR); i1 = min(N, int((start + dur) * SR))
    tt = np.arange(i1 - i0) / SR
    seg = (np.sin(2 * np.pi * freq * tt) + 0.4 * np.sin(4 * np.pi * freq * tt)
           + 0.12 * np.sin(6 * np.pi * freq * tt)) * np.exp(-tt * 3.2) * amp
    out[i0:i1] = seg
    return out

def kick(start, amp=0.5):
    out = np.zeros(N)
    dur = 0.28; i0 = int(start * SR); i1 = min(N, i0 + int(dur * SR))
    tt = np.arange(i1 - i0) / SR
    freq = 42 + 88 * np.exp(-tt * 14)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    out[i0:i1] = amp * np.sin(phase) * np.exp(-tt * 9)
    return out

def hat(start, amp=0.10, dur=0.05):
    out = np.zeros(N)
    i0 = int(start * SR); i1 = min(N, i0 + int(dur * SR))
    out[i0:i1] = amp * rng.standard_normal(i1 - i0) * np.exp(-np.arange(i1 - i0) / (SR * 0.012))
    return out

def crackle(amp=0.16, density=26):
    out = np.zeros(N)
    rnd = random.Random(42)
    for _ in range(density * int(DUR)):
        s = rnd.uniform(0, DUR - 0.05)
        i0 = int(s * SR); ln = rnd.randint(80, 900)
        i1 = min(N, i0 + ln)
        seg = rng.standard_normal(i1 - i0) * amp * np.exp(-np.arange(i1 - i0) / (ln / 3))
        out[i0:i1] += seg
    return out

def save(name, mono, peak=0.82):
    mono = np.asarray(mono, dtype=np.float64)
    # gentle stereo widening: slightly decorrelated right channel
    right = np.roll(mono, 37) * 0.92 + mono * 0.18
    stereo = np.stack([mono, right], axis=1)
    m = np.max(np.abs(stereo)) or 1.0
    stereo = stereo / m * peak
    # 80ms fade in/out
    f = int(0.5 * SR)
    stereo[:f] *= np.linspace(0, 1, f)[:, None]
    stereo[-f:] *= np.linspace(1, 0, f)[:, None]
    path = os.path.join(AUDIO, name)
    pcm = (stereo * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", path)

A2, C3, E3, G3, B2, D3, F3 = 110.0, 130.81, 164.81, 196.0, 123.47, 146.83, 174.61
A3, C4, E4, G4, D4, F4 = 220.0, 261.63, 329.63, 392.0, 293.66, 349.23

# 1 dark_pad — cinematic drone, Am add9
save("dark_pad.wav", pad([A2, E3, B2, C3], 0.20) + 0.35 * pad([A3, E4], 0.08))

# 2 pulse — dark pad + 124bpm kick/hats + low pluck pulse
bpm = 124; beat = 60 / bpm
track = pad([A2, C3, E3], 0.13)
s = 0.0
while s < DUR - 1:
    track += kick(s, 0.55)
    track += hat(s + beat / 2, 0.09)
    track += pluck(A2, s, 0.4, 0.20)
    s += beat
save("pulse.wav", track)

# 3 news — tense ostinato (seconds ticking) + pad pedal
track = pad([A2, A2 * 1.5], 0.10)
notes = [A3, A3, C4, A3, E4, A3, G4, E4]
s = 0.25; i = 0
while s < DUR - 1:
    track += pluck(notes[i % len(notes)], s, 0.5, 0.20)
    track += hat(s, 0.05)
    s += beat / 2; i += 1
save("news.wav", track)

# 4 playful — bright major pentatonic pluck melody, light beat
track = pad([C3, G3, E3], 0.10)
melody = [C4, E4, G4, E4, A3, C4, D4, E4, G4, A3, G4, E4, D4, C4]
s = 0.3
for n in melody * 3:
    if s > DUR - 1.5: break
    track += pluck(n, s, 0.8, 0.24)
    s += beat
s = 0.0
while s < DUR - 1:
    track += kick(s, 0.32); track += hat(s + beat / 2, 0.07)
    s += beat * 2
save("playful.wav", track)

# 5 silent — wobbly old-piano-ish pad + crackle
track = pad([A2, E3, C4], 0.13, trem_hz=0.35, trem_depth=0.4) + crackle(0.20, 30)
save("silent.wav", track)

# 6 water — gentle major pad + sparse droplets (pluck high notes)
track = pad([C3, E3, G3, D4], 0.12, trem_hz=0.05, trem_depth=0.18)
s = 0.6
for n in [E4, G4, C4, D4, E4, A3, G4, E4] * 3:
    if s > DUR - 1.5: break
    track += pluck(n * 2, s, 1.1, 0.13)
    s += 0.83
save("water.wav", track)

print("audio done")

# --- treated image assets (sepia plates for the silent-film style) ---
FFMPEG = os.environ.get("FFMPEG_BIN", "/tmp/asfiled-tools/node_modules/@ffmpeg-installer/linux-x64/ffmpeg")
sepia = {
    "02_comet_sea.jpg": "sepia_comet.jpg",
    "10_old_sage.jpg": "sepia_sage.jpg",
    "01_night_village.jpg": "sepia_village.jpg",
    "03_empty_throne.jpg": "sepia_throne.jpg",
}
for src, dst in sepia.items():
    vf = ("eq=contrast=1.08:saturation=0.18:brightness=-0.03,"
          "colorbalance=rs=0.12:gs=0.05:bs=-0.10:rm=0.06:bm=-0.06,"
          "noise=alls=14:allf=t,format=yuv420p")
    subprocess.run([FFMPEG, "-v", "error", "-i", os.path.join(IMAGES, src),
                    "-vf", vf, "-q:v", "2", "-y", os.path.join(IMAGES, dst)], check=True)
    print("sepia", dst)

# film grain tile (grey noise PNG used as overlay at low opacity)
import struct, zlib
def write_png_gray(path, w, h, fn):
    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
    raw = b""
    rnd = random.Random(11)
    for y in range(h):
        raw += b"\x00" + bytes(fn(x, y, rnd) for x in range(w))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
write_png_gray(os.path.join(IMAGES, "grain.png"), 512, 512,
               lambda x, y, r: r.randint(0, 255))
print("grain tile done")
