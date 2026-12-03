"""
Legendre Song That Never Ends — 53-TET Makam & True Hilbert Stereo Fix
----------------------------------------------------------------------
Community DSP & microtonal upgrade for @Renkasha's Legendre polynomial song.

Fixes applied over the raw mono sine draft:
  1. True 53-TET Makam scales (Rast -> Hicaz -> Huseyni/Rast) anchored on 111 Hz
     instead of raw integer multiples [111..888 Hz].
  2. Zero-anchored smooth ADSR/Hann note envelopes multiplied by |P_n(x)| so
     zero boundary pop/click artifacts occur (replaces `0.25 + 0.75 * env`).
  3. True `scipy.signal.hilbert` 90-degree analytic stereo field (Re -> L, Im -> R)
     applied to the Legendre multipole voices (P1..P5).
  4. Removes dead P0(x) = 1 modulation and duplicate 55.5 Hz / (111 * 0.5) drone.
  5. Warm acoustic overtone profile (Ney / bowed string harmonics + subtle vibrato)
     and lush stereo multi-tap reverb at 48 kHz.
"""

import json
import math
import os
import numpy as np
from numpy.polynomial.legendre import legval
from scipy.io.wavfile import write
from scipy.signal import hilbert

SR = 48000
DUR = 22.0  # Crisp 22.0s showcase cycle (seamless Rast -> Hicaz -> Rast arc)
N = int(SR * DUR)
t = np.linspace(0.0, DUR, N, endpoint=False)
x = 2.0 * (t / DUR) - 1.0  # [-1, 1] domain for Legendre polynomials

# Anchor on Joshua's 111 Hz root (octave up = 222 Hz for melodic register)
F_ROOT = 111.0
F_MEL = 222.0

def tet53(base_hz, steps):
    return base_hz * (2.0 ** (steps / 53.0))

# Classical 53-TET Makam scales
RAST = [0, 9, 17, 22, 31, 40, 48, 53]
HICAZ = [0, 5, 17, 22, 31, 36, 48, 53]
HUSEYNI = [0, 8, 17, 22, 31, 41, 48, 53]

# Precompute Legendre polynomials P1..P6 (skipping constant P0 = 1)
P = {}
for deg in range(1, 7):
    coeffs = [0] * deg + [1]
    pn = legval(x, coeffs)
    P[deg] = pn / (np.max(np.abs(pn)) + 1e-12)

L = np.zeros(N, dtype=np.float64)
R = np.zeros(N, dtype=np.float64)

# ------------------------------------------------------------------
# 1. Warm Foundation Drone (55.5 Hz sub + 111 Hz root + 31/53 fifth)
# ------------------------------------------------------------------
f_sub = F_ROOT * 0.5           # 55.5 Hz (no duplicate!)
f_fifth = tet53(F_ROOT, 31)    # 166.54 Hz (pure 3/2 fifth in 53-TET)
drone_mod = 0.78 + 0.22 * np.abs(P[2])  # Living P2(x) breathing instead of constant P0
L += 0.17 * drone_mod * (0.55 * np.sin(2 * np.pi * f_sub * t)
                         + 0.30 * np.sin(2 * np.pi * F_ROOT * t)
                         + 0.15 * np.sin(2 * np.pi * f_fifth * t))
R += 0.17 * drone_mod * (0.55 * np.sin(2 * np.pi * (f_sub + 0.18) * t)
                         + 0.30 * np.sin(2 * np.pi * (F_ROOT + 0.22) * t)
                         + 0.15 * np.sin(2 * np.pi * (f_fifth - 0.15) * t))

# ------------------------------------------------------------------
# 2. 3-Cycle 53-TET Makam Sequence with Zero-Click Legendre Envelopes
# ------------------------------------------------------------------
cycles = [
    ("RAST", RAST, 0.0, 7.2),
    ("HICAZ", HICAZ, 7.2, 14.6),
    ("HUSEYNI / RAST", HUSEYNI, 14.6, 22.0),
]

note_events = []
for c_idx, (m_name, scale, t0_c, t1_c) in enumerate(cycles):
    c_dur = t1_c - t0_c
    n_notes = len(scale)
    step_dt = c_dur / n_notes
    for i, step in enumerate(scale):
        start = t0_c + i * step_dt
        note_dur = min(step_dt * 1.45, DUR - start)
        s0 = int(start * SR)
        s1 = min(N, int((start + note_dur) * SR))
        if s1 <= s0:
            continue
        tt = np.arange(s1 - s0) / SR
        u = tt / max(1e-6, note_dur)
        local_x = 2.0 * u - 1.0

        # Smooth zero-anchored window (ZERO clicks!) modulated by |P_deg(local_x)|
        deg = min(i + 1, 6)
        leg_env = np.abs(legval(local_x, [0] * deg + [1]))
        leg_env = leg_env / (np.max(leg_env) + 1e-12)
        smooth_win = np.sin(np.pi * u) ** 1.35  # Starts at 0.0, ends at 0.0!
        env = smooth_win * (0.45 + 0.55 * leg_env)

        freq = tet53(F_MEL, step)
        # Gentle organic microtonal vibrato + warm acoustic Ney/string overtones
        vib = 1.0 + 0.0032 * np.sin(2 * np.pi * 4.6 * tt) * np.clip(tt * 3.0, 0, 1)
        ph = 2 * np.pi * np.cumsum(freq * vib) / SR
        tone = (0.68 * np.sin(ph)
                + 0.21 * np.sin(2 * ph)
                + 0.08 * np.sin(3 * ph)
                + 0.03 * np.sin(4 * ph))

        pan = -0.45 + 0.90 * (i / max(1, n_notes - 1)) * (1 if c_idx % 2 == 0 else -1)
        amp = 0.19 if i in (0, 4, 7) else 0.15
        L[s0:s1] += amp * env * tone * math.cos((pan + 1) * math.pi / 4)
        R[s0:s1] += amp * env * tone * math.sin((pan + 1) * math.pi / 4)
        note_events.append({"t0": round(start, 3), "t1": round(start + note_dur, 3), "makam": m_name, "step": step, "deg": deg, "freq": round(freq, 2)})

# ------------------------------------------------------------------
# 3. True Hilbert 90-Degree Stereo Legendre Multipole Voices (P1..P5)
# ------------------------------------------------------------------
multipole_steps = [(1, 0, 0.08), (2, 17, 0.07), (3, 31, 0.06), (4, 41, 0.05), (5, 53, 0.045)]
mp_sig = np.zeros(N, dtype=np.float64)
for deg, st, g in multipole_steps:
    f_mp = tet53(F_MEL, st)
    mp_sig += g * P[deg] * (0.75 * np.sin(2 * np.pi * f_mp * t) + 0.25 * np.sin(4 * np.pi * f_mp * t))

# True analytic signal via scipy.signal.hilbert: Re -> Left, Im (90 deg) -> Right!
mp_analytic = hilbert(mp_sig)
L += 0.72 * np.real(mp_analytic)
R += 0.72 * np.imag(mp_analytic)

# ------------------------------------------------------------------
# 4. Crystalline High-Octave 53-TET Accents (Riemann-Inspired Shimmer)
# ------------------------------------------------------------------
accent_times = np.linspace(1.2, DUR - 2.4, 12)
accent_steps = [31, 40, 53, 36, 17, 31, 48, 41, 53, 31, 41, 53]
for idx, (at, st) in enumerate(zip(accent_times, accent_steps)):
    s0 = int(at * SR)
    dur_a = int(1.8 * SR)
    s1 = min(N, s0 + dur_a)
    tt = np.arange(s1 - s0) / SR
    f_a = tet53(F_MEL * 2.0, st)
    env_a = (1.0 - np.exp(-tt * 70.0)) * np.exp(-tt * 3.2)
    bell = 0.085 * env_a * (0.72 * np.sin(2 * np.pi * f_a * tt) + 0.28 * np.sin(2 * np.pi * f_a * 2.002 * tt))
    pan = -0.55 if idx % 2 == 0 else 0.55
    L[s0:s1] += bell * math.cos((pan + 1) * math.pi / 4)
    R[s0:s1] += bell * math.sin((pan + 1) * math.pi / 4)

# ------------------------------------------------------------------
# 5. Lush Studio Stereo Multi-Tap Reverb + Soft Limiter
# ------------------------------------------------------------------
taps_L = [(int(0.039 * SR), 0.24), (int(0.091 * SR), 0.17), (int(0.163 * SR), 0.11), (int(0.247 * SR), 0.07)]
taps_R = [(int(0.043 * SR), 0.24), (int(0.103 * SR), 0.17), (int(0.179 * SR), 0.11), (int(0.269 * SR), 0.07)]
wL, wR = np.copy(L), np.copy(R)
for dly, g in taps_L:
    wL[dly:] += g * R[:-dly]
for dly, g in taps_R:
    wR[dly:] += g * L[:-dly]

fade_io = np.clip(t / 0.8, 0.0, 1.0) * np.clip((DUR - t) / 1.4, 0.0, 1.0)
wL *= fade_io
wR *= fade_io

stereo = np.stack([wL, wR], axis=1)
peak = np.max(np.abs(stereo)) + 1e-12
stereo = np.tanh((stereo / peak) * 1.45) / np.tanh(1.45) * 0.90

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out_wav = os.path.join(base_dir, "audio", "legendre_song_53tet_fixed.wav")
os.makedirs(os.path.dirname(out_wav), exist_ok=True)
write(out_wav, SR, (stereo * 32767.0).astype(np.int16))
print(f"Saved fixed 48 kHz stereo 53-TET Legendre audio: {out_wav}")

# Optional lightweight telemetry export for video visualization
tel_dir = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7\scratch\legendre_viz"
if os.path.isdir(os.path.dirname(tel_dir)):
    os.makedirs(tel_dir, exist_ok=True)
    fps = 30
    n_fr = int(DUR * fps)
    frames = []
    for f in range(n_fr):
        tf = f / fps
        s_idx = min(N - 1, int(tf * SR))
        s_win = stereo[max(0, s_idx - 800):min(N, s_idx + 800)]
        rms = float(np.sqrt(np.mean(s_win ** 2)))
        # Active note
        cur_m, cur_st, cur_deg, cur_f = "RAST", 0, 1, 222.0
        for ev in note_events:
            if ev["t0"] <= tf <= ev["t1"]:
                cur_m, cur_st, cur_deg, cur_f = ev["makam"], ev["step"], ev["deg"], ev["freq"]
        wl_nm = 750.0 - (cur_st / 53.0) * 370.0
        frames.append({
            "t": round(tf, 3),
            "x": round(2.0 * (tf / DUR) - 1.0, 4),
            "p": [round(float(P[d][s_idx]), 4) for d in range(1, 7)],
            "rms": round(rms, 4),
            "makam": cur_m,
            "step": cur_st,
            "deg": cur_deg,
            "freq": cur_f,
            "wl_nm": round(wl_nm, 1),
        })
    with open(os.path.join(tel_dir, "telemetry.json"), "w", encoding="utf-8") as fp:
        json.dump({"fps": fps, "dur": DUR, "n_frames": n_fr, "frames": frames}, fp)
    print("Exported telemetry for video showcase.")
