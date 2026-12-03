"""
Sub-Riemann Theta(p) = (ln p)^2 -> gamma_1 (14.1347) Threshold-Triggered 53-TET Demo
===================================================================================
Demonstrates two sub-threshold prime modes summing past gamma_1 = 14.1347:
  - t = 0.0..7.0s (Pre-Jump, Makam Hicaz): p1=11 (5.75) + p2=13 (6.58) -> Sum = 12.33 < 14.1347
  - t = 7.0..14.0s (Post-Jump, Makam Rast): p1=13 (6.58) + p2=17 (8.03) -> Sum = 14.61 >= 14.1347
Warm 53-TET cello/ney/kanun + scipy.signal.hilbert 90-deg stereo + crisp 720p30 visuals.
"""

import math
import os
import subprocess
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, filtfilt, hilbert

OUT_DIR = Path(r"c:\Users\maat\Documents\antigravity\wonderful-raman\demos\sub_riemann_53tet")
OUT_DIR.mkdir(parents=True, exist_ok=True)
WAV_PATH = OUT_DIR / "sub_riemann_53tet.wav"
MP4_PATH = OUT_DIR / "sub_riemann_53tet_demo.mp4"
QA_PATH = OUT_DIR / "qa_frame_9s.png"

SR = 48000
DUR = 14.0
FPS = 30
W, H = 1280, 720
GAMMA1 = 14.134725
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]


def coma_hz(base_hz, k):
    return base_hz * (2.0 ** (k / 53.0))


def lowpass(sig, cutoff, order=3):
    b, a = butter(order, min(cutoff / (0.5 * SR), 0.98), btype="low")
    return filtfilt(b, a, sig)


def adsr(n, a_s, d_s, sus, r_s):
    a, d, r = max(1, int(a_s * SR)), max(1, int(d_s * SR)), max(1, int(r_s * SR))
    if a + d + r >= n:
        a, r = max(1, int(n * 0.25)), max(1, int(n * 0.35))
        d = max(0, n - a - r)
    s = max(0, n - a - d - r)
    return np.concatenate([
        0.5 * (1 - np.cos(np.pi * np.linspace(0, 1, a))),
        np.linspace(1.0, sus, d) if d > 0 else np.array([]),
        np.full(s, sus) if s > 0 else np.array([]),
        sus * 0.5 * (1 + np.cos(np.pi * np.linspace(0, 1, r))),
    ])[:n]


def cello_pad(dur_s, freq, amp=0.22, warm_hz=950.0):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    vib = 1.0 + 0.002 * np.sin(2 * np.pi * 4.5 * t)
    sig = np.zeros(n)
    for mult, va in [(1.0, 1.0), (2 ** (4 / 1200), 0.65), (2 ** (-4 / 1200), 0.65), (0.5, 0.5)]:
        ph = 2 * np.pi * np.cumsum(freq * mult * vib) / SR
        v = sum(w * np.sin(k * ph) for k, w in [(1, 1.0), (2, 0.58), (3, 0.34), (4, 0.16)])
        sig += va * v
    sig = lowpass(sig, warm_hz)
    return amp * sig * adsr(n, 0.6, 0.4, 0.85, 0.9) / (np.max(np.abs(sig)) + 1e-8)


def ney_note(dur_s, freq, glide_from=None, amp=0.22, rng=None):
    rng = rng or np.random.default_rng(11)
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    f = freq + ((glide_from - freq) * np.exp(-t / 0.12) if glide_from else 0.0)
    f = f * (1.0 + 0.004 * (1 - np.exp(-t / 0.35)) * np.sin(2 * np.pi * 5.0 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.32 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    breath = lowpass(rng.normal(0, 1, n), 2400.0) * 0.05
    raw = lowpass(tone + breath, min(3600.0, freq * 6.0))
    return amp * raw * adsr(n, 0.18, 0.15, 0.80, 0.32) / (np.max(np.abs(raw)) + 1e-8)


def kanun_pluck(dur_s, freq, amp=0.12, rng=None):
    rng = rng or np.random.default_rng(17)
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = sum((1.0 / (k ** 1.25)) * np.sin(2 * np.pi * freq * k * t) * np.exp(-t * (1.5 + 0.8 * k)) for k in range(1, 8))
    fi, fo = min(int(0.004 * SR), n), min(int(0.04 * SR), n)
    sig[:fi] *= np.linspace(0, 1, fi)
    sig[-fo:] *= np.linspace(1, 0, fo)
    return amp * sig / (np.max(np.abs(sig)) + 1e-8)


def mix(L, R, mono, t0, pan=0.0, width=0.38):
    i0 = int(t0 * SR)
    i1 = min(len(L), i0 + len(mono))
    seg = mono[:max(0, i1 - i0)]
    if len(seg) < 8:
        return
    q = np.imag(hilbert(seg))
    lb, rb = seg + width * 0.5 * q, seg - width * 0.5 * q
    th = (pan + 1.0) * (math.pi / 4.0)
    L[i0:i1] += lb * math.cos(th)
    R[i0:i1] += rb * math.sin(th)


def build_audio():
    rng = np.random.default_rng(141347)
    N = int(SR * DUR)
    L, R = np.zeros(N), np.zeros(N)
    D2, D3, D4 = 73.416, 146.832, 293.665

    # Pre-Jump (0..7s): Makam Hicaz [0, 5, 17, 22, 31] (sub-threshold tension)
    mix(L, R, cello_pad(7.4, D2, amp=0.24, warm_hz=850.0), 0.0, pan=0.0)
    mix(L, R, cello_pad(6.6, coma_hz(D3, 5), amp=0.12, warm_hz=900.0), 0.4, pan=-0.25)
    for t0, dur, k, kf in [(0.6, 1.8, 5, 0), (2.5, 1.7, 17, 5), (4.3, 2.2, 22, 17)]:
        mix(L, R, ney_note(dur, coma_hz(D4, k), coma_hz(D4, kf), amp=0.20, rng=rng), t0, pan=-0.12)
    for i, k in enumerate([0, 5, 17, 5, 17, 22, 17, 5]):
        mix(L, R, kanun_pluck(1.1, coma_hz(D4, k), amp=0.08, rng=rng), 0.8 + i * 0.72, pan=-0.3 + 0.1 * (i % 3))

    # t = 7.00s: Threshold Crossing Chime (gamma_1 = 14.1347) -> Makam Rast Resolution!
    mix(L, R, kanun_pluck(3.2, coma_hz(D4, 31), amp=0.22, rng=rng), 7.00, pan=0.0, width=0.55)
    mix(L, R, kanun_pluck(3.2, coma_hz(D4, 53), amp=0.16, rng=rng), 7.04, pan=0.25, width=0.55)

    # Post-Jump (7.0..14.0s): Warm Makam Rast [0, 9, 17, 22, 31, 40, 53]
    mix(L, R, cello_pad(7.0, D2, amp=0.25, warm_hz=1250.0), 6.9, pan=0.0)
    mix(L, R, cello_pad(6.8, coma_hz(D3, 17), amp=0.15, warm_hz=1400.0), 7.1, pan=0.25)
    mix(L, R, cello_pad(6.8, coma_hz(D3, 31), amp=0.16, warm_hz=1500.0), 7.1, pan=-0.25)
    for t0, dur, k, kf in [(7.4, 2.0, 31, 22), (9.4, 1.8, 17, 31), (11.2, 2.6, 0, 9)]:
        mix(L, R, ney_note(dur, coma_hz(D4, k), coma_hz(D4, kf), amp=0.22, rng=rng), t0, pan=0.05)
    for i, k in enumerate([0, 9, 17, 31, 40, 53, 31, 0]):
        mix(L, R, kanun_pluck(1.8, coma_hz(D4, k), amp=0.09, rng=rng), 7.3 + i * 0.75, pan=math.sin(i) * 0.35)

    # Simple warm reverb
    wl, wr = np.zeros_like(L), np.zeros_like(R)
    for dt, g in [(0.037, 0.32), (0.067, 0.24), (0.113, 0.17), (0.191, 0.11)]:
        d = int(dt * SR)
        wl[d:] += g * L[:-d] + 0.25 * g * R[:-d]
        wr[d:] += g * R[:-d] + 0.25 * g * L[:-d]
    L, R = L + 0.24 * lowpass(wl, 3000.0), R + 0.24 * lowpass(wr, 3000.0)

    fi, fo = int(0.25 * SR), int(1.0 * SR)
    L[:fi] *= np.linspace(0, 1, fi)
    R[:fi] *= np.linspace(0, 1, fi)
    L[-fo:] *= 0.5 * (1 + np.cos(np.pi * np.linspace(0, 1, fo)))
    R[-fo:] *= 0.5 * (1 + np.cos(np.pi * np.linspace(0, 1, fo)))

    pk = max(float(np.max(np.abs(L))), float(np.max(np.abs(R))), 1e-8)
    L, R = L / pk * 0.86, R / pk * 0.86
    buf = np.empty(N * 2, dtype=np.int16)
    buf[0::2] = np.clip(L * 32767, -32768, 32767).astype(np.int16)
    buf[1::2] = np.clip(R * 32767, -32768, 32767).astype(np.int16)
    with wave.open(str(WAV_PATH), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(buf.tobytes())


def get_font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoeui.ttf" if not bold else r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arial.ttf" if not bold else r"C:\Windows\Fonts\arialbd.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def render_frame(t):
    img = Image.new("RGB", (W, H), (7, 10, 16))
    draw = ImageDraw.Draw(img)
    f_xs = get_font(15)
    f_sm = get_font(18)
    f_md = get_font(23, bold=True)
    f_lg = get_font(34, bold=True)
    f_xl = get_font(44, bold=True)

    post = t >= 7.0
    accent = (34, 227, 172) if post else (244, 180, 72)

    # Top header
    draw.text((48, 28), "SUB-RIEMANN  Θ(p) = (ln p)²  ×  GÜNEŞ DİLİ 53-TET SONIFICATION", fill=(215, 225, 240), font=f_xs)
    draw.text((W - 310, 28), f"{'POST-JUMP · MAKAM RAST' if post else 'PRE-JUMP · MAKAM HİCAZ'}", fill=accent, font=f_xs)
    draw.line((48, 58, W - 48, 58), fill=(35, 45, 64), width=1)

    # Left panel: (ln p)^2 ladder up to gamma_1 = 14.1347
    gx, gy, gw, gh = 54, 110, 590, 500
    draw.rounded_rectangle((gx, gy, gx + gw, gy + gh), radius=16, fill=(12, 17, 28), outline=(38, 52, 76), width=1)
    draw.text((gx + 24, gy + 20), "PRIME LOG-SQUARED LADDER  (p = 2 .. 43)", fill=(160, 180, 210), font=f_xs)

    # Threshold line gamma_1 = 14.1347
    y_gam = gy + gh - 50 - (GAMMA1 / 16.0) * (gh - 110)
    for xx in range(gx + 24, gx + gw - 24, 14):
        draw.line((xx, y_gam, min(xx + 8, gx + gw - 24), y_gam), fill=(244, 201, 107), width=2)
    draw.text((gx + 28, y_gam - 24), "γ₁ ≈ 14.1347  (1st Riemann Zero Threshold)", fill=(244, 201, 107), font=f_xs)

    bar_w = 24
    gap = 13
    for idx, p in enumerate(PRIMES):
        th = (math.log(p)) ** 2
        bx = gx + 36 + idx * (bar_w + gap)
        bh = (th / 16.0) * (gh - 110)
        by = gy + gh - 50 - bh
        is_pair = (p in (11, 13)) if not post else (p in (13, 17))
        col = (34, 227, 172) if (is_pair and post) else ((255, 164, 88) if is_pair else ((244, 201, 107) if p == 43 else (68, 96, 138)))
        draw.rounded_rectangle((bx, by, bx + bar_w, gy + gh - 50), radius=4, fill=col)
        draw.text((bx + 2, gy + gh - 40), str(p), fill=(190, 204, 224), font=f_xs)

    # Right panel: Threshold Merging Simulation
    rx, ry, rw, rh = 676, 110, 550, 500
    draw.rounded_rectangle((rx, ry, rx + rw, ry + rh), radius=16, fill=(12, 17, 28), outline=accent, width=2)

    cx, cy = rx + rw // 2, ry + 205
    if not post:
        sep = 110 - 20 * math.sin(t * 1.4)
        for dx, col, lbl in [(-sep, (86, 208, 255), "p₁=11 (5.75)"), (sep, (255, 164, 88), "p₂=13 (6.58)")]:
            r = 56 + 6 * math.sin(t * 4.0)
            draw.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), outline=col, width=4)
            draw.text((cx + dx - 52, cy + 72), lbl, fill=col, font=f_xs)
        draw.text((rx + 36, ry + 325), "Θ₁ + Θ₂ = 12.33 < 14.1347", fill=(255, 175, 100), font=f_lg)
        draw.text((rx + 36, ry + 375), "Sub-threshold tension · Makam Hicaz", fill=(200, 212, 230), font=f_sm)
    else:
        pulse = 8 * math.sin((t - 7.0) * 3.5)
        for rr, w, col in [(96 + pulse, 5, (34, 227, 172)), (68 - pulse * 0.5, 3, (244, 201, 107))]:
            draw.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=col, width=w)
        draw.text((rx + 36, ry + 325), "Θ₁ + Θ₂ = 14.61 ≥ 14.1347", fill=(34, 227, 172), font=f_lg)
        draw.text((rx + 36, ry + 375), "p₁=13 + p₂=17 crossed γ₁ · Makam Rast!", fill=(225, 248, 238), font=f_sm)

    draw.text((rx + 36, ry + 425), f"f(p) = π(ln p)² GHz  ·  Hilbert 90° Stereo", fill=(150, 170, 200), font=f_xs)

    # Bottom progress bar
    draw.line((48, H - 56, W - 48, H - 56), fill=(35, 45, 64), width=1)
    draw.text((48, H - 42), "WERR Lab · Exploratory 53-TET Sonification of @Ellyrox110 Sub-Riemann Threshold", fill=(170, 185, 208), font=f_xs)
    prog = min(1.0, max(0.0, t / DUR))
    draw.rectangle((0, H - 5, int(W * prog), H), fill=accent)

    if abs(t - 9.0) < 0.02:
        img.save(QA_PATH)
    return img.tobytes()


def main():
    build_audio()
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(WAV_PATH),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest",
        str(MP4_PATH),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(int(DUR * FPS)):
        proc.stdin.write(render_frame(i / FPS))
    proc.stdin.close()
    proc.wait()
    print(f"OK MP4: {MP4_PATH} ({MP4_PATH.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
