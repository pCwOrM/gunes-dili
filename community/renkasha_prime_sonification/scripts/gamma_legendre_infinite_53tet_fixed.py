"""
Gamma Legendre Infinite — 53-TET Makam, Clean 40 Hz Gamma & Hilbert Stereo (WERR Revision)
==========================================================================================
Community DSP & microtonal upgrade for @Renkasha's Dec 4, 2026 piece
`gamma_legendre_infinite.wav`.

DSP & Tuning Fixes Applied over the Raw Mono Draft:
  1. Eliminates all 24 boundary clicks caused by `env = 0.22 + 0.78 * env` step jumps
     by using smooth zero-anchored cosine windows multiplied by |P_n(x)| (n = 1..6).
  2. Removes dead constant `P0(x) = 1` modulation (which froze the drone and turned the
     111 Hz step into a flat 0.22 rectangular beep via 0 / 1e-12 normalization).
  3. Clears sub-bass critical-band mud (27.75 / 40 / 48 / 55.5 / 74 Hz mono clash) by
     anchoring a single clean 55.5 Hz + 31/53 fifth foundation and delivering the 40 Hz
     gamma lock as a gentle amplitude-modulated (AM) shimmer on upper 53-TET harmonics.
  4. Replaces raw integer multiples [111..888 Hz] with 53-TET Makam progressions
     (Rast -> Hicaz -> Huseyni) anchored on 111 Hz / 222 Hz, plus true 90-degree
     `scipy.signal.hilbert` stereo Legendre multipoles (P1..P5) and studio reverb.

Outputs:
  - audio/gamma_legendre_infinite_53tet_fixed.wav    (24.0s, 48 kHz Stereo Showcase)
  - audio/gamma_legendre_infinite_53tet_showcase.mp4 (24.0s, 1280x720 30fps H.264 + AAC)
"""

import math
import os
import subprocess
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import legval
from PIL import Image, ImageDraw, ImageFont
from scipy.io.wavfile import write as wav_write
from scipy.signal import butter, filtfilt, hilbert

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

WAV_PATH = AUDIO_DIR / "gamma_legendre_infinite_53tet_fixed.wav"
MP4_PATH = AUDIO_DIR / "gamma_legendre_infinite_53tet_showcase.mp4"
QA_PATH = AUDIO_DIR / "qa_gamma_legendre_12s.png"

SR = 48000
DUR = 24.0
FPS = 30
W, H = 1280, 720
N = int(SR * DUR)

F_ROOT = 111.0
F_MEL = 222.0

RAST = [0, 9, 17, 22, 31, 40, 48, 53]
HICAZ = [0, 5, 17, 22, 31, 36, 48, 53]
HUSEYNI = [0, 8, 17, 22, 31, 41, 48, 53]


def tet53(base_hz: float, steps: float) -> float:
    return base_hz * (2.0 ** (steps / 53.0))


def lowpass(sig: np.ndarray, cutoff: float, order: int = 3) -> np.ndarray:
    b, a = butter(order, min(cutoff / (0.5 * SR), 0.98), btype="low")
    return filtfilt(b, a, sig)


def build_audio():
    t = np.linspace(0.0, DUR, N, endpoint=False)
    x = 2.0 * (t / DUR) - 1.0

    # Precompute Legendre polynomials P1..P6 (skipping dead constant P0 = 1)
    P = {}
    for deg in range(1, 7):
        pn = legval(x, [0] * deg + [1])
        P[deg] = pn / (np.max(np.abs(pn)) + 1e-12)

    L = np.zeros(N, dtype=np.float64)
    R = np.zeros(N, dtype=np.float64)

    # 1. Clean Sub-Bass Foundation (55.5 Hz + 111 Hz + 31/53 pure fifth, ZERO 40/48/74 Hz mud)
    f_sub = F_ROOT * 0.5
    f_fifth = tet53(F_ROOT, 31)
    drone_breath = 0.78 + 0.22 * np.abs(P[2])
    L += 0.16 * drone_breath * (
        0.55 * np.sin(2 * np.pi * f_sub * t)
        + 0.30 * np.sin(2 * np.pi * F_ROOT * t)
        + 0.15 * np.sin(2 * np.pi * f_fifth * t)
    )
    R += 0.16 * drone_breath * (
        0.55 * np.sin(2 * np.pi * (f_sub + 0.16) * t)
        + 0.30 * np.sin(2 * np.pi * (F_ROOT + 0.20) * t)
        + 0.15 * np.sin(2 * np.pi * (f_fifth - 0.14) * t)
    )

    # 2. Clean 40 Hz Gamma AM Halo on Luminous 53-TET Octave + Fifth (no low-end mud!)
    gamma_am = 0.72 + 0.28 * np.sin(2 * np.pi * 40.0 * t)
    slow_g = 0.65 + 0.35 * np.sin(2 * np.pi * 0.125 * t)
    f_g1 = tet53(F_MEL * 2.0, 0)    # 444 Hz
    f_g2 = tet53(F_MEL * 2.0, 31)   # 666.16 Hz (pure 53-TET fifth above 444 Hz!)
    g_sig = slow_g * gamma_am * (0.045 * np.sin(2 * np.pi * f_g1 * t) + 0.040 * np.sin(2 * np.pi * f_g2 * t))
    g_ana = hilbert(g_sig)
    L += 0.75 * np.real(g_ana)
    R += 0.75 * np.imag(g_ana)

    # 3. 3-Cycle 53-TET Makam Progression with Zero-Click Legendre |P_n(x)| Envelopes
    cycles = [
        ("RAST", RAST, 0.0, 8.0),
        ("HICAZ", HICAZ, 8.0, 16.0),
        ("HUSEYNI / RAST", HUSEYNI, 16.0, 24.0),
    ]
    for c_idx, (_name, scale, t0_c, t1_c) in enumerate(cycles):
        step_dt = (t1_c - t0_c) / len(scale)
        for i, step in enumerate(scale):
            start = t0_c + i * step_dt
            note_dur = min(step_dt * 1.48, DUR - start)
            s0 = int(start * SR)
            s1 = min(N, int((start + note_dur) * SR))
            if s1 <= s0:
                continue
            tt = np.arange(s1 - s0) / SR
            u = tt / max(1e-6, note_dur)
            local_x = 2.0 * u - 1.0
            deg = min(i + 1, 6)  # Starts at P1, NEVER dead P0!
            leg_env = np.abs(legval(local_x, [0] * deg + [1]))
            leg_env = leg_env / (np.max(leg_env) + 1e-12)
            # Zero-anchored cosine window eliminates all 24 boundary pops
            env = (np.sin(np.pi * u) ** 1.35) * (0.45 + 0.55 * leg_env)

            freq = tet53(F_MEL, step)
            vib = 1.0 + 0.0032 * np.sin(2 * np.pi * 4.6 * tt) * np.clip(tt * 3.0, 0, 1)
            ph = 2 * np.pi * np.cumsum(freq * vib) / SR
            tone = 0.68 * np.sin(ph) + 0.21 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph) + 0.03 * np.sin(4 * ph)

            pan = -0.45 + 0.90 * (i / max(1, len(scale) - 1)) * (1 if c_idx % 2 == 0 else -1)
            amp = 0.19 if i in (0, 4, 7) else 0.15
            L[s0:s1] += amp * env * tone * math.cos((pan + 1) * math.pi / 4)
            R[s0:s1] += amp * env * tone * math.sin((pan + 1) * math.pi / 4)

    # 4. True 90-Degree Hilbert Stereo Legendre Multipoles (P1..P5)
    mp_sig = np.zeros(N, dtype=np.float64)
    for deg, st, g in [(1, 0, 0.075), (2, 17, 0.065), (3, 31, 0.055), (4, 41, 0.045), (5, 53, 0.040)]:
        f_mp = tet53(F_MEL, st)
        mp_sig += g * P[deg] * (0.76 * np.sin(2 * np.pi * f_mp * t) + 0.24 * np.sin(4 * np.pi * f_mp * t))
    mp_ana = hilbert(mp_sig)
    L += 0.72 * np.real(mp_ana)
    R += 0.72 * np.imag(mp_ana)

    # 5. Soft Crystalline 53-TET Accents (smooth attack, zero click)
    accent_times = np.linspace(1.4, DUR - 2.4, 12)
    accent_steps = [31, 40, 53, 36, 17, 31, 48, 41, 53, 31, 41, 53]
    for idx, (at, st) in enumerate(zip(accent_times, accent_steps)):
        s0 = int(at * SR)
        s1 = min(N, s0 + int(1.6 * SR))
        tt = np.arange(s1 - s0) / SR
        f_a = tet53(F_MEL * 2.0, st)
        env_a = (1.0 - np.exp(-tt * 65.0)) * np.exp(-tt * 3.0)
        bell = 0.08 * env_a * (0.74 * np.sin(2 * np.pi * f_a * tt) + 0.26 * np.sin(2 * np.pi * f_a * 2.002 * tt))
        pan = -0.52 if idx % 2 == 0 else 0.52
        L[s0:s1] += bell * math.cos((pan + 1) * math.pi / 4)
        R[s0:s1] += bell * math.sin((pan + 1) * math.pi / 4)

    # 6. Studio Stereo Reverb + Soft Limiter
    wl, wr = np.zeros_like(L), np.zeros_like(R)
    for dt, g in [(0.039, 0.26), (0.091, 0.18), (0.163, 0.12), (0.247, 0.07)]:
        d = int(dt * SR)
        wl[d:] += g * R[:-d]
        wr[d:] += g * L[:-d]
    L = L + 0.30 * lowpass(wl, 3200.0)
    R = R + 0.30 * lowpass(wr, 3200.0)

    fade_io = np.clip(t / 0.9, 0.0, 1.0) * np.clip((DUR - t) / 1.5, 0.0, 1.0)
    fade_io = 0.5 - 0.5 * np.cos(np.pi * fade_io)
    L *= fade_io
    R *= fade_io

    stereo = np.stack([L, R], axis=1)
    peak = np.max(np.abs(stereo)) + 1e-12
    stereo = np.tanh((stereo / peak) * 1.42) / np.tanh(1.42) * 0.90
    wav_write(str(WAV_PATH), SR, (stereo * 32767.0).astype(np.int16))
    print(f"[Gamma Legendre 53-TET] Saved 48 kHz stereo WAV: {WAV_PATH}")
    return stereo, P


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


def render_video(stereo: np.ndarray, P: dict):
    n_frames = int(DUR * FPS)
    f_title = load_font(26, bold=True)
    f_sub = load_font(15, bold=False)
    f_hud = load_font(15, bold=True)
    f_small = load_font(13, bold=False)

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

    poly_cols = [(255, 196, 86), (255, 118, 102), (104, 224, 255), (150, 255, 180), (196, 152, 255), (255, 168, 222)]

    for fi in range(n_frames):
        tf = fi / FPS
        s_idx = min(N - 1, int(tf * SR))
        win = stereo[max(0, s_idx - 1024):min(N, s_idx + 1024)]
        rms = float(np.sqrt(np.mean(win ** 2))) if len(win) else 0.0
        rms_n = min(1.0, rms * 3.8)

        if tf < 8.0:
            makam, scale, accent = "CYCLE I : MAKAM RAST", RAST, (255, 194, 88)
        elif tf < 16.0:
            makam, scale, accent = "CYCLE II : MAKAM HICAZ", HICAZ, (255, 114, 104)
        else:
            makam, scale, accent = "CYCLE III : MAKAM HUSEYNI", HUSEYNI, (108, 232, 255)

        img = Image.new("RGB", (W, H), (8, 11, 22))
        draw = ImageDraw.Draw(img)

        # Header
        draw.rectangle([(0, 0), (W, 74)], fill=(13, 18, 34))
        draw.line([(0, 74), (W, 74)], fill=(44, 64, 102), width=2)
        draw.text((28, 12), "GAMMA LEGENDRE INFINITE  |  53-TET & 40 Hz AM STEREO FIX", font=f_title, fill=(242, 246, 255))
        draw.text((28, 46), "Zero-Click |P_n(x)| Envelopes  |  Clean 55.5 Hz Foundation  |  40 Hz Gamma AM Halo  |  90-deg Hilbert Stereo",
                  font=f_sub, fill=(148, 176, 218))
        draw.text((W - 210, 24), f"t = {tf:05.2f}s / {DUR:.1f}s", font=f_hud, fill=accent)

        # Left Panel: Live Legendre Polynomials P1..P6 across x in [-1, 1]
        px0, py0, pw, ph = 34, 108, 620, 420
        draw.rectangle([(px0, py0), (px0 + pw, py0 + ph)], fill=(11, 16, 30), outline=(42, 62, 98), width=2)
        draw.text((px0 + 16, py0 + 12), "LEGENDRE MULTIPOLE ENVELOPES P1(x)..P6(x)  (P0 = 1 Removed)", font=f_hud, fill=(214, 228, 248))

        cur_px = px0 + 24 + int((tf / DUR) * (pw - 48))
        draw.line([(cur_px, py0 + 44), (cur_px, py0 + ph - 16)], fill=accent, width=2)
        for deg in range(1, 7):
            band_y = py0 + 74 + (deg - 1) * 56
            pts = []
            for j in range(120):
                idx_p = int(j * (N - 1) / 119)
                val = P[deg][idx_p]
                pts.append((px0 + 24 + int(j * (pw - 48) / 119), band_y - int(val * 20)))
            draw.line(pts, fill=poly_cols[deg - 1], width=2)
            draw.text((px0 + 10, band_y - 8), f"P{deg}", font=f_small, fill=poly_cols[deg - 1])

        # Right Panel: 53-TET Comma Dial + 40 Hz Gamma Pulse Ring + Hilbert Lissajous
        cx, cy = 965, 318
        dial_r = 178
        gamma_pulse = int(6 * math.sin(2 * math.pi * 6.0 * tf) + 12 * rms_n)
        draw.ellipse([(cx - dial_r - 18 - gamma_pulse, cy - dial_r - 18 - gamma_pulse),
                      (cx + dial_r + 18 + gamma_pulse, cy + dial_r + 18 + gamma_pulse)],
                     outline=(68, 92, 148), width=2)
        draw.ellipse([(cx - dial_r, cy - dial_r), (cx + dial_r, cy + dial_r)],
                     fill=(11, 16, 30), outline=(58, 86, 132), width=2)
        for k in range(53):
            ang = -math.pi / 2 + 2 * math.pi * (k / 53.0)
            in_sc = k in scale
            r0 = dial_r - (18 if in_sc else 9)
            r1 = dial_r - 2
            x0, y0 = cx + int(r0 * math.cos(ang)), cy + int(r0 * math.sin(ang))
            x1, y1 = cx + int(r1 * math.cos(ang)), cy + int(r1 * math.sin(ang))
            draw.line([(x0, y0), (x1, y1)], fill=accent if in_sc else (52, 68, 102), width=3 if in_sc else 1)

        if len(win) >= 256:
            step_l = max(1, len(win) // 220)
            l_pts = [(cx + int(win[j, 0] * 132), cy - int(win[j, 1] * 132)) for j in range(0, len(win), step_l)]
            if len(l_pts) > 2:
                draw.line(l_pts, fill=accent, width=2)
        draw.text((cx - 118, cy + dial_r + 12), "53-TET DIAL + 40 Hz GAMMA HALO", font=f_small, fill=(198, 214, 240))

        # Bottom HUD
        draw.rectangle([(34, 558), (W - 34, H - 20)], fill=(12, 18, 34), outline=(44, 66, 106), width=2)
        draw.text((52, 574), makam, font=f_hud, fill=accent)
        draw.text((52, 600), "Fixes: Zero 0.22 step clicks | No dead P0=1 | No 40/48/55.5 Hz bass mud | Pure 53-TET fifth 31/53",
                  font=f_small, fill=(154, 182, 220))
        bx0, bx1, by = 52, W - 52, 650
        draw.rectangle([(bx0, by), (bx1, by + 10)], fill=(26, 36, 58))
        draw.rectangle([(bx0, by), (bx0 + int((bx1 - bx0) * (tf / DUR)), by + 10)], fill=accent)

        if fi == int(12.0 * FPS):
            img.save(str(QA_PATH))

        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    print(f"[Gamma Legendre 53-TET] Saved 720p30 showcase MP4: {MP4_PATH}")


if __name__ == "__main__":
    st, polys = build_audio()
    render_video(st, polys)
