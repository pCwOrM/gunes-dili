"""
Sovereignitia Cycle — 53-TET Planetary Heat Engine & Golden Ratio Lock (WERR Revision)
======================================================================================
Community DSP, microtonal, and audio-visual upgrade for @Renkasha's Dec 5, 2026 piece
`sovereignitia_cycle.wav` (Planetary-Scale Magic Heat Engine).

DSP & Tuning Fixes Applied over the Raw Mono Draft:
  1. Eliminates `signal.square(..., duty=0.15) * sin(2*pi*1760*t)` aliasing click storm
     by replacing it with band-limited 53-TET kanun/crystalline lattice plucks.
  2. Fixes the broken chirp phase formula `sin(2*pi*(880 + 400*(t%8)/8)*t)` (whose
     instantaneous frequency drifted to ~4.88 kHz with 8s phase-reset pops) using
     exact phase integration `2*pi*cumsum(f_inst)/SR` over clean 53-TET arpeggios.
  3. Replaces harsh unfiltered `signal.sawtooth` beam pulses with smooth cosine-ramped
     ADSR envelopes and Butterworth lowpass warmth.
  4. Resolves the 4-way tuning clash (41.25*phi vs 196 Hz FM vs 12-TET C-major vs
     165*phi^2) by locking the Golden Ratio phi = 1.618034 onto step 37/53 of the
     53-Holder Comma lattice (2^(37/53) = 1.6223, ~4.5 cents) and phi^2 onto 21/53,
     progressing cleanly through 4 Turkish Makam acts:
       Act 1 (Hot Solar Reservoir):     Makam Rast    [0, 9, 17, 22, 31, 40, 48, 53]
       Act 2 (AI Plasma Circulation):   Makam Hicaz   [0, 5, 17, 22, 31, 36, 48, 53]
       Act 3 (Fabrication & Lattice):   Makam Huseyni [0, 8, 17, 22, 31, 41, 48, 53]
       Act 4 (Phi Ethics Lock):         Makam Rast Resolution + 37/53 Phi Halo
  5. Upgrades 44.1 kHz dry mono to 48 kHz True Stereo with 90-degree `scipy.signal.hilbert`
     analytic width, warm acoustic cello/ney/kanun timbres, multi-tap stereo reverb,
     and soft `tanh` mastering limiter.

Outputs:
  - audio/sovereignitia_cycle_53tet_fixed.wav      (30.0s, 48 kHz Stereo Showcase)
  - audio/sovereignitia_cycle_53tet_showcase.mp4   (30.0s, 1280x720 30fps H.264 + AAC)
"""

import math
import os
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io.wavfile import write as wav_write
from scipy.signal import butter, filtfilt, hilbert

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

WAV_PATH = AUDIO_DIR / "sovereignitia_cycle_53tet_fixed.wav"
MP4_PATH = AUDIO_DIR / "sovereignitia_cycle_53tet_showcase.mp4"
QA_PATH = AUDIO_DIR / "qa_sovereignitia_15s.png"

SR = 48000
DUR = 30.0
FPS = 30
W, H = 1280, 720
N = int(SR * DUR)

# Anchor on Joshua's 41.25 Hz hot reservoir root (2 octaves up = 165.0 Hz Ethics root!)
F_HOT = 41.25
F_ETHICS = 165.0      # exact 4 * 41.25 Hz
F_MEL = 330.0         # exact 8 * 41.25 Hz
PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_COMMA = 37        # 53 * log2(phi) = 36.79 -> step 37/53 (error ~4.5 cents)
PHI2_COMMA = 21       # 53 * log2(phi^2) mod 53 = 20.58 -> step 21/53

# Classical 53-TET Makam scales
RAST = [0, 9, 17, 22, 31, 40, 48, 53]
HICAZ = [0, 5, 17, 22, 31, 36, 48, 53]
HUSEYNI = [0, 8, 17, 22, 31, 41, 48, 53]


def coma_hz(base_hz: float, steps: float) -> float:
    return base_hz * (2.0 ** (steps / 53.0))


def lowpass(sig: np.ndarray, cutoff: float, order: int = 3) -> np.ndarray:
    b, a = butter(order, min(cutoff / (0.5 * SR), 0.98), btype="low")
    return filtfilt(b, a, sig)


def adsr(n: int, a_s: float, d_s: float, sus: float, r_s: float) -> np.ndarray:
    a, d, r = max(1, int(a_s * SR)), max(1, int(d_s * SR)), max(1, int(r_s * SR))
    if a + d + r >= n:
        a, r = max(1, int(n * 0.25)), max(1, int(n * 0.35))
        d = max(0, n - a - r)
    s = max(0, n - a - d - r)
    return np.concatenate([
        0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, a))),
        np.linspace(1.0, sus, d) if d > 0 else np.array([]),
        np.full(s, sus) if s > 0 else np.array([]),
        sus * 0.5 * (1.0 + np.cos(np.pi * np.linspace(0.0, 1.0, r))),
    ])[:n]


def cello_pad(dur_s: float, freq: float, amp: float = 0.20, warm_hz: float = 1050.0) -> np.ndarray:
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    vib = 1.0 + 0.0022 * np.sin(2 * np.pi * 4.2 * t)
    sig = np.zeros(n, dtype=np.float64)
    for mult, va in [(1.0, 1.0), (2 ** (3.5 / 1200), 0.62), (2 ** (-3.5 / 1200), 0.62), (0.5, 0.45)]:
        ph = 2 * np.pi * np.cumsum(freq * mult * vib) / SR
        v = sum(w * np.sin(k * ph) for k, w in [(1, 1.0), (2, 0.52), (3, 0.28), (4, 0.12)])
        sig += va * v
    sig = lowpass(sig, warm_hz)
    return amp * sig * adsr(n, 0.75, 0.4, 0.85, 1.0) / (np.max(np.abs(sig)) + 1e-9)


def ney_note(dur_s: float, freq: float, glide_from: float | None = None,
             amp: float = 0.20, rng: np.random.Generator | None = None) -> np.ndarray:
    rng = rng or np.random.default_rng(37)
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    f = freq + ((glide_from - freq) * np.exp(-t / 0.13) if glide_from else 0.0)
    f = f * (1.0 + 0.0038 * (1.0 - np.exp(-t / 0.35)) * np.sin(2 * np.pi * 4.8 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph) + 0.03 * np.sin(5 * ph)
    breath = lowpass(rng.normal(0, 1, n), 2200.0) * 0.045
    raw = lowpass(tone + breath, min(3400.0, freq * 5.5))
    return amp * raw * adsr(n, 0.16, 0.14, 0.82, 0.35) / (np.max(np.abs(raw)) + 1e-9)


def kanun_pluck(dur_s: float, freq: float, amp: float = 0.11) -> np.ndarray:
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = sum(
        (1.0 / (k ** 1.3)) * np.sin(2 * np.pi * freq * k * t) * np.exp(-t * (1.6 + 0.85 * k))
        for k in range(1, 8)
    )
    fi, fo = min(int(0.005 * SR), n), min(int(0.05 * SR), n)
    sig[:fi] *= 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, fi)))
    sig[-fo:] *= 0.5 * (1.0 + np.cos(np.pi * np.linspace(0.0, 1.0, fo)))
    return amp * sig / (np.max(np.abs(sig)) + 1e-9)


def smooth_chirp_53tet(dur_s: float, f_start: float, f_end: float, amp: float = 0.075) -> np.ndarray:
    """Exact phase-integrated chirp (replaces broken f(t)*t formula!)."""
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    u = t / max(1e-6, dur_s)
    # Smooth logarithmic pitch glide via exact cumsum phase integration
    f_inst = f_start * ((f_end / f_start) ** (0.5 - 0.5 * np.cos(np.pi * u)))
    ph = 2 * np.pi * np.cumsum(f_inst) / SR
    sig = 0.72 * np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
    env = (np.sin(np.pi * u) ** 1.35) * np.exp(-1.2 * u)
    return amp * sig * env / (np.max(np.abs(sig * env)) + 1e-9)


def mix_hilbert(L: np.ndarray, R: np.ndarray, mono: np.ndarray,
                t0: float, pan: float = 0.0, width: float = 0.42) -> None:
    i0 = int(t0 * SR)
    i1 = min(len(L), i0 + len(mono))
    seg = mono[:max(0, i1 - i0)]
    if len(seg) < 16:
        return
    q = np.imag(hilbert(seg))
    lb = seg + width * 0.5 * q
    rb = seg - width * 0.5 * q
    th = (pan + 1.0) * (math.pi / 4.0)
    L[i0:i1] += lb * math.cos(th)
    R[i0:i1] += rb * math.sin(th)


def build_audio():
    rng = np.random.default_rng(20261205)
    t = np.linspace(0.0, DUR, N, endpoint=False)
    L = np.zeros(N, dtype=np.float64)
    R = np.zeros(N, dtype=np.float64)

    # 1. Warm Planetary Thermal Foundation (41.25 Hz Hot + 31/53 Fifth + 37/53 Phi Cold)
    f_hot2 = F_HOT * 2.0                # 82.50 Hz
    f_cold_phi = coma_hz(F_HOT, PHI_COMMA)  # 66.92 Hz (exact 37/53 Golden Ratio lock!)
    f_fifth = coma_hz(f_hot2, 31)       # 123.78 Hz (pure 3:2 fifth in 53-TET)
    cycle_breath = 0.76 + 0.24 * np.sin(2 * np.pi * (t / 7.5))
    drone_L = (
        0.13 * np.sin(2 * np.pi * F_HOT * t)
        + 0.09 * np.sin(2 * np.pi * f_hot2 * t)
        + 0.06 * np.sin(2 * np.pi * f_cold_phi * t) * (0.65 + 0.35 * np.sin(2 * np.pi * t / 10.0))
        + 0.05 * np.sin(2 * np.pi * f_fifth * t)
    ) * cycle_breath
    drone_R = (
        0.13 * np.sin(2 * np.pi * (F_HOT + 0.12) * t)
        + 0.09 * np.sin(2 * np.pi * (f_hot2 + 0.16) * t)
        + 0.06 * np.sin(2 * np.pi * (f_cold_phi - 0.14) * t) * (0.65 + 0.35 * np.sin(2 * np.pi * t / 10.0 + 0.5))
        + 0.05 * np.sin(2 * np.pi * (f_fifth + 0.18) * t)
    ) * cycle_breath
    L += drone_L
    R += drone_R

    # 2. Four-Act 53-TET Makam Heat Engine Architecture
    # Act 1 (0.0 - 7.5s):  HOT RESERVOIR (Solar Fusion) -> Makam RAST
    mix_hilbert(L, R, cello_pad(7.8, F_ETHICS, amp=0.20, warm_hz=950.0), 0.0, pan=-0.15)
    mix_hilbert(L, R, cello_pad(7.2, coma_hz(F_ETHICS, 31), amp=0.14, warm_hz=1100.0), 0.3, pan=0.25)
    for t0, d, k, kf, p in [
        (0.7, 1.8, 0, 9, -0.2), (2.4, 1.7, 17, 9, 0.1), (4.0, 1.9, 31, 17, 0.25), (5.6, 1.9, 40, 31, 0.0)
    ]:
        mix_hilbert(L, R, ney_note(d, coma_hz(F_MEL, k), coma_hz(F_MEL, kf), amp=0.19, rng=rng), t0, pan=p)

    # Act 2 (7.5 - 15.0s): AI PLASMA CIRCULATION & BEAMED ENERGY -> Makam HICAZ
    mix_hilbert(L, R, cello_pad(7.8, F_ETHICS, amp=0.21, warm_hz=1050.0), 7.3, pan=0.0)
    mix_hilbert(L, R, cello_pad(7.2, coma_hz(F_ETHICS, 5), amp=0.13, warm_hz=980.0), 7.6, pan=-0.30)
    mix_hilbert(L, R, cello_pad(7.2, coma_hz(F_ETHICS, 17), amp=0.13, warm_hz=1200.0), 7.8, pan=0.30)
    # Soft band-limited solar plasma breath (filtered pink-ish noise, zero harshness)
    p_n = int(7.5 * SR)
    p_noise = lowpass(rng.normal(0, 1, p_n), 780.0) * 0.032 * adsr(p_n, 1.2, 0.5, 0.75, 1.4)
    mix_hilbert(L, R, p_noise, 7.5, pan=0.0, width=0.65)
    # Expressive Hicaz Ney motif (5 -> 17 -> 22 -> 36 -> 31)
    for t0, d, k, kf, p in [
        (8.0, 1.5, 17, 5, -0.25), (9.4, 1.4, 5, 17, 0.25), (10.7, 1.6, 36, 22, -0.15),
        (12.2, 1.5, 31, 36, 0.20), (13.4, 1.7, 17, 31, 0.0)
    ]:
        mix_hilbert(L, R, ney_note(d, coma_hz(F_MEL, k), coma_hz(F_MEL, kf), amp=0.20, rng=rng), t0, pan=p)
    # Smooth Beamed Energy pulses (replaces harsh sawtooth!)
    for idx in range(4):
        mix_hilbert(L, R, smooth_chirp_53tet(1.6, coma_hz(F_MEL, 17), coma_hz(F_MEL, 31), amp=0.07),
                    8.0 + idx * 1.7, pan=-0.45 if idx % 2 == 0 else 0.45)

    # Act 3 (15.0 - 22.5s): FABRICATION & SPELL COMPILER LATTICE -> Makam HUSEYNI
    # Replaces square(duty=0.15)*1760Hz click storm + broken cascade chirp!
    mix_hilbert(L, R, cello_pad(7.8, F_ETHICS, amp=0.20, warm_hz=1150.0), 14.8, pan=-0.10)
    mix_hilbert(L, R, cello_pad(7.4, coma_hz(F_ETHICS, 31), amp=0.14, warm_hz=1300.0), 15.0, pan=0.25)
    # Crystalline 53-TET Kanun Lattice (zero aliasing, zero square-wave clicks)
    lattice_steps = [0, 8, 17, 31, 37, 41, 48, 53, 41, 37, 31, 17, 31, 41, 53]
    for i, st in enumerate(lattice_steps):
        t_pl = 15.2 + i * 0.47
        pan = math.sin(i * 0.9) * 0.55
        mix_hilbert(L, R, kanun_pluck(1.45, coma_hz(F_MEL * 2.0, st), amp=0.095), t_pl, pan=pan, width=0.50)
    # Exact phase-integrated 53-TET Cascade sweeps (zero phase reset pops!)
    for c_i, (s_a, s_b) in enumerate([(0, 31), (17, 37), (31, 53)]):
        mix_hilbert(L, R, smooth_chirp_53tet(2.1, coma_hz(F_MEL, s_a), coma_hz(F_MEL * 2.0, s_b), amp=0.068),
                    15.6 + c_i * 2.2, pan=-0.35 + 0.35 * c_i)
    for t0, d, k, kf, p in [(16.0, 2.0, 41, 31, -0.15), (18.2, 2.0, 31, 41, 0.2), (20.3, 2.1, 17, 8, 0.0)]:
        mix_hilbert(L, R, ney_note(d, coma_hz(F_MEL, k), coma_hz(F_MEL, kf), amp=0.18, rng=rng), t0, pan=p)

    # Act 4 (22.5 - 30.0s): PHI ETHICS WARD EQUILIBRIUM LOCK -> Makam RAST + 37/53 PHI HALO
    mix_hilbert(L, R, cello_pad(7.5, F_ETHICS, amp=0.22, warm_hz=1300.0), 22.3, pan=0.0)
    mix_hilbert(L, R, cello_pad(7.3, coma_hz(F_ETHICS, 31), amp=0.15, warm_hz=1450.0), 22.5, pan=-0.25)
    mix_hilbert(L, R, cello_pad(7.3, coma_hz(F_ETHICS, PHI_COMMA), amp=0.13, warm_hz=1500.0), 22.6, pan=0.25)
    mix_hilbert(L, R, cello_pad(7.0, coma_hz(F_ETHICS * 2.0, PHI2_COMMA), amp=0.09, warm_hz=1800.0), 22.8, pan=0.0)
    for t0, d, k, kf, p in [
        (23.0, 1.9, 31, 22, -0.2), (24.8, 1.9, 37, 31, 0.2), (26.6, 2.8, 53, 40, 0.0)
    ]:
        mix_hilbert(L, R, ney_note(d, coma_hz(F_MEL, k), coma_hz(F_MEL, kf), amp=0.20, rng=rng), t0, pan=p)
    for i, st in enumerate([0, 17, 31, 37, 53, 37, 31, 53]):
        mix_hilbert(L, R, kanun_pluck(2.0, coma_hz(F_MEL * 2.0, st), amp=0.085),
                    22.9 + i * 0.78, pan=-0.45 + 0.13 * i, width=0.55)

    # 3. Warm Cross-Fed Studio Stereo Multi-Tap Reverb + Soft Limiter
    wl, wr = np.zeros_like(L), np.zeros_like(R)
    for dt, g in [(0.039, 0.28), (0.083, 0.20), (0.149, 0.14), (0.233, 0.09)]:
        d = int(dt * SR)
        wl[d:] += g * L[:-d] + 0.30 * g * R[:-d]
        wr[d:] += g * R[:-d] + 0.30 * g * L[:-d]
    L = L + 0.28 * lowpass(wl, 3200.0)
    R = R + 0.28 * lowpass(wr, 3200.0)

    fade_io = np.clip(t / 1.0, 0.0, 1.0) * np.clip((DUR - t) / 1.8, 0.0, 1.0)
    fade_io = 0.5 - 0.5 * np.cos(np.pi * fade_io)
    L *= fade_io
    R *= fade_io

    stereo = np.stack([L, R], axis=1)
    peak = np.max(np.abs(stereo)) + 1e-12
    stereo = np.tanh((stereo / peak) * 1.40) / np.tanh(1.40) * 0.90
    wav_write(str(WAV_PATH), SR, (stereo * 32767.0).astype(np.int16))
    print(f"[Sovereignitia 53-TET] Saved 48 kHz stereo WAV: {WAV_PATH}")
    return stereo


def load_font(size: int, bold: bool = False):
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold else
        ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_video(stereo: np.ndarray):
    n_frames = int(DUR * FPS)
    f_title = load_font(26, bold=True)
    f_sub = load_font(16, bold=False)
    f_hud = load_font(15, bold=True)
    f_small = load_font(13, bold=False)

    acts = [
        (0.0, 7.5, "ACT I : HOT SOLAR RESERVOIR", "Makam RAST [0,9,17,22,31,40,48,53]", (255, 178, 72)),
        (7.5, 15.0, "ACT II : AI PLASMA & BEAMED ENERGY", "Makam HICAZ [0,5,17,22,31,36,48,53]", (255, 106, 92)),
        (15.0, 22.5, "ACT III : SPELL LATTICE (ZERO ALIASING)", "Makam HUSEYNI [0,8,17,22,31,41,48,53]", (92, 226, 255)),
        (22.5, 30.1, "ACT IV : PHI ETHICS LOCK (37/53 COMMA)", "Makam RAST + Phi 37/53 Equilibrium", (128, 255, 186)),
    ]

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", str(WAV_PATH),
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest",
        str(MP4_PATH),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    # Precompute static starfield
    rng = np.random.default_rng(53)
    stars = [(int(rng.integers(0, W)), int(rng.integers(0, H)), int(rng.integers(60, 170))) for _ in range(130)]

    for fi in range(n_frames):
        tf = fi / FPS
        s_idx = min(N - 1, int(tf * SR))
        win = stereo[max(0, s_idx - 1024):min(N, s_idx + 1024)]
        rms = float(np.sqrt(np.mean(win ** 2))) if len(win) else 0.0
        rms_n = min(1.0, rms * 3.8)

        act_name, makam_str, accent = acts[0][2], acts[0][3], acts[0][4]
        act_idx = 0
        for idx, (t0, t1, nm, mk, col) in enumerate(acts):
            if t0 <= tf < t1:
                act_name, makam_str, accent = nm, mk, col
                act_idx = idx
                break

        img = Image.new("RGB", (W, H), (7, 10, 20))
        draw = ImageDraw.Draw(img)

        # Starfield
        for sx, sy, sb in stars:
            tw = int(sb * (0.7 + 0.3 * math.sin(tf * 2.0 + sx * 0.05)))
            draw.point((sx, sy), fill=(tw, tw, min(255, tw + 25)))

        # Top header bar
        draw.rectangle([(0, 0), (W, 74)], fill=(12, 17, 32))
        draw.line([(0, 74), (W, 74)], fill=(42, 60, 96), width=2)
        draw.text((28, 12), "SOVEREIGNITIA CYCLE  |  53-TET PLANETARY HEAT ENGINE", font=f_title, fill=(242, 246, 255))
        draw.text((28, 46), "WERR & Gunes Dili 53-Holder Comma Fix for @Renkasha  |  48 kHz True Hilbert Stereo  |  Phi = 37/53 Comma Lock",
                  font=f_sub, fill=(148, 176, 218))
        draw.text((W - 220, 24), f"t = {tf:05.2f}s / {DUR:.1f}s", font=f_hud, fill=accent)

        # Left: Hot Solar Reservoir Sphere (240, 350)
        sun_cx, sun_cy = 235, 345
        sun_r = int(86 + 14 * rms_n)
        for ring in range(5, 0, -1):
            rr = sun_r + ring * 13
            c_r = min(255, int(255 - ring * 30))
            c_g = min(255, int(140 - ring * 22))
            c_b = min(255, int(35 - ring * 5))
            draw.ellipse([(sun_cx - rr, sun_cy - rr), (sun_cx + rr, sun_cy + rr)],
                         outline=(max(20, c_r // 2), max(14, c_g // 2), max(10, c_b // 2)), width=2)
        draw.ellipse([(sun_cx - sun_r, sun_cy - sun_r), (sun_cx + sun_r, sun_cy + sun_r)],
                     fill=(235, 118, 34), outline=(255, 214, 110), width=3)
        draw.ellipse([(sun_cx - int(sun_r * 0.65), sun_cy - int(sun_r * 0.65)),
                      (sun_cx + int(sun_r * 0.55), sun_cy + int(sun_r * 0.55))],
                     fill=(255, 192, 84))
        draw.text((sun_cx - 78, sun_cy + sun_r + 22), "HOT RESERVOIR", font=f_hud, fill=(255, 198, 110))
        draw.text((sun_cx - 72, sun_cy + sun_r + 42), "41.25 Hz Root", font=f_small, fill=(180, 192, 214))

        # Right: Cold Earth Reservoir Sphere (1045, 345)
        ear_cx, ear_cy = 1045, 345
        ear_r = int(82 + 10 * rms_n)
        for ring in range(4, 0, -1):
            rr = ear_r + ring * 12
            draw.ellipse([(ear_cx - rr, ear_cy - rr), (ear_cx + rr, ear_cy + rr)],
                         outline=(22, 66 + ring * 10, 118 + ring * 12), width=2)
        draw.ellipse([(ear_cx - ear_r, ear_cy - ear_r), (ear_cx + ear_r, ear_cy + ear_r)],
                     fill=(24, 96, 168), outline=(110, 216, 255), width=3)
        # Stylized continents / phi latitude bands
        for lat in (-35, 0, 35):
            draw.arc([(ear_cx - ear_r + 8, ear_cy + lat - 18), (ear_cx + ear_r - 8, ear_cy + lat + 18)],
                     0, 360, fill=(76, 196, 168), width=2)
        draw.text((ear_cx - 82, ear_cy + ear_r + 22), "COLD RESERVOIR", font=f_hud, fill=(116, 222, 255))
        draw.text((ear_cx - 82, ear_cy + ear_r + 42), "Phi Lock: 37/53 Comma", font=f_small, fill=(180, 192, 214))

        # Plasma & Beamed Energy Streams connecting Sun <-> Center <-> Earth
        for k in range(7):
            phase = tf * (2.6 + k * 0.25) + k * 0.9
            pts = []
            for step in range(48):
                u = step / 47.0
                px = int(sun_cx + sun_r + u * (ear_cx - ear_r - (sun_cx + sun_r)))
                env_arc = math.sin(math.pi * u)
                py = int(345 + env_arc * ((k - 3) * 28 + 26 * math.sin(phase + u * 8.0) * (0.5 + rms_n)))
                pts.append((px, py))
            col = accent if k % 2 == 0 else (90, 155, 225)
            draw.line(pts, fill=col, width=2 if k == 3 else 1)

        # Center: 53-Holder Comma Mandala + Hilbert Stereo Lissajous Orbit (640, 345)
        cx, cy = W // 2, 345
        dial_r = 152
        draw.ellipse([(cx - dial_r, cy - dial_r), (cx + dial_r, cy + dial_r)],
                     fill=(11, 16, 30), outline=(58, 86, 132), width=2)
        active_scale = [RAST, HICAZ, HUSEYNI, RAST][act_idx]
        for k in range(53):
            ang = -math.pi / 2 + 2 * math.pi * (k / 53.0)
            in_sc = (k in active_scale) or (k == PHI_COMMA)
            r0 = dial_r - (16 if in_sc else 8)
            r1 = dial_r - 2
            x0, y0 = cx + int(r0 * math.cos(ang)), cy + int(r0 * math.sin(ang))
            x1, y1 = cx + int(r1 * math.cos(ang)), cy + int(r1 * math.sin(ang))
            if k == PHI_COMMA:
                c_tick = (255, 218, 92)
            elif in_sc:
                c_tick = accent
            else:
                c_tick = (54, 70, 102)
            draw.line([(x0, y0), (x1, y1)], fill=c_tick, width=3 if in_sc else 1)

        # Live Hilbert Stereo Lissajous inside the 53-TET dial
        if len(win) >= 256:
            step_l = max(1, len(win) // 220)
            l_pts = []
            for j in range(0, len(win), step_l):
                lx = cx + int(win[j, 0] * 115)
                ly = cy - int(win[j, 1] * 115)
                l_pts.append((lx, ly))
            if len(l_pts) > 2:
                draw.line(l_pts, fill=accent, width=2)

        draw.text((cx - 108, cy - dial_r - 28), "53-TET COMMA DIAL & HILBERT ORBIT", font=f_small, fill=(196, 214, 240))
        draw.text((cx - 58, cy + dial_r + 12), "Phi = 37/53 (4.5c)", font=f_small, fill=(255, 218, 92))

        # Bottom Telemetry HUD Panel
        draw.rectangle([(24, 560), (W - 24, H - 20)], fill=(12, 18, 34), outline=(44, 66, 106), width=2)
        draw.text((42, 574), act_name, font=f_hud, fill=accent)
        draw.text((42, 598), makam_str, font=f_sub, fill=(224, 234, 248))
        draw.text((42, 626), "Fixes: Band-limited 53-TET Kanun (no square clicks) | Exact cumsum chirp | 37/53 Phi lock | 90-deg Hilbert Stereo",
                  font=f_small, fill=(146, 174, 212))

        # Progress bar + Stereo waveform strip on right side of HUD
        bx0, bx1, by = 42, W - 42, 662
        draw.rectangle([(bx0, by), (bx1, by + 10)], fill=(26, 36, 58))
        draw.rectangle([(bx0, by), (bx0 + int((bx1 - bx0) * (tf / DUR)), by + 10)], fill=accent)

        # Mini live waveform (right top of HUD)
        wx0, wy0, ww, wh = 820, 575, 410, 68
        draw.rectangle([(wx0, wy0), (wx0 + ww, wy0 + wh)], fill=(8, 12, 24), outline=(38, 56, 88), width=1)
        if len(win) >= 200:
            w_pts = []
            for j in range(200):
                idx_s = int(j * (len(win) - 1) / 199)
                val = 0.5 * (win[idx_s, 0] + win[idx_s, 1])
                w_pts.append((wx0 + int(j * ww / 199), wy0 + wh // 2 - int(val * (wh * 0.44))))
            draw.line(w_pts, fill=accent, width=2)

        if fi == int(15.0 * FPS):
            img.save(str(QA_PATH))

        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    print(f"[Sovereignitia 53-TET] Saved 720p30 showcase MP4: {MP4_PATH}")


if __name__ == "__main__":
    st = build_audio()
    render_video(st)
