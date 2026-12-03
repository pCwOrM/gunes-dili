import json
import math
import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import hilbert

SRC_TELEMETRY = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7\scratch\schumann3d\telemetry.json"
OUT_DIR = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7\scratch\schumann_cinema"
os.makedirs(OUT_DIR, exist_ok=True)
OUT_WAV = os.path.join(OUT_DIR, "cinema_audio_48k.wav")

with open(SRC_TELEMETRY, "r", encoding="utf-8") as fp:
    tel = json.load(fp)

SR = 48000
DUR = 28.0
N = int(SR * DUR)
t = np.linspace(0.0, DUR, N, endpoint=False)

# Resample real Tomsk telemetry across 28.0s
t_old = np.linspace(0.0, DUR, len(tel["frames"]))
energy = np.interp(t, t_old, [d["energy_s"] for d in tel["frames"]])
spike = np.interp(t, t_old, [d["spike_s"] for d in tel["frames"]])
modes = [np.interp(t, t_old, [d["modes"][k] for d in tel["frames"]]) for k in range(5)]

# Fundamental: real Schumann 7.83 Hz x 32 = 250.56 Hz
F0 = 7.83 * 32.0
def tet53(steps):
    return F0 * (2.0 ** (steps / 53.0))

# Smooth act envelopes:
# Act 1 (0.0 - 6.5s):  RAST (Serenity & Balance)
# Act 2 (6.5 - 14.0s): HICAZ (Lightning Q-Burst Tension & Awe)
# Act 3 (14.0 - 21.0s): HUZZAM (Tomsk Blackout Silence & Solitude)
# Act 4 (21.0 - 28.0s): RAST RESOLUTION (Cumiana Heartbeat & Hope)
def act_env(t_arr, t0, t1, fade=1.1):
    up = np.clip((t_arr - t0) / fade, 0.0, 1.0)
    dn = np.clip((t1 - t_arr) / fade, 0.0, 1.0)
    return 0.5 - 0.5 * np.cos(np.pi * np.minimum(up, dn))

e1 = act_env(t, -0.5, 7.2, 1.2)
e2 = act_env(t, 5.8, 14.6, 1.1)
e3 = act_env(t, 13.5, 21.6, 1.2)
e4 = act_env(t, 20.4, 28.6, 1.3)

L = np.zeros(N, dtype=np.float64)
R = np.zeros(N, dtype=np.float64)

def add_pad(steps, env, gain, pan_spread=0.45, shimmer=0.0):
    global L, R
    for i, st in enumerate(steps):
        f = tet53(st)
        vib = 1.0 + 0.0022 * np.sin(2 * np.pi * (0.35 + i * 0.11) * t)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        # Warm ney / string harmonic blend
        sig = 0.68 * np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
        if shimmer > 0:
            sig += shimmer * np.sin(4 * ph + 0.5)
        p = -pan_spread + (2 * pan_spread * i / max(1, len(steps) - 1))
        L += gain * env * sig * math.cos((p + 1) * math.pi / 4)
        R += gain * env * sig * math.sin((p + 1) * math.pi / 4)

# Act 1: RAST (Serenity, Balance) — open 5th & major-like neutral 3rd (17/53)
add_pad([-53, 0, 17, 31, 53], e1, 0.16, 0.5)

# Act 2: HICAZ (Tension, Awe, Lightning) — poignant augmented 2nd (5 -> 17) + sub rumble
add_pad([-53, 0, 5, 17, 31, 36], e2 * (0.75 + 0.55 * np.clip(spike * 2.5, 0, 1)), 0.16, 0.65, shimmer=0.06)

# Act 3: HUZZAM (Solitude, Deep Silence) — sparse, fragile, hollow
add_pad([-53, 0, 8, 22], e3 * 0.55, 0.11, 0.35)

# Act 4: RAST RESOLUTION (Hope, Warmth, Reassurance) — luminous major-open Rast chord
add_pad([-53, 0, 9, 17, 31, 40, 53], e4, 0.17, 0.6, shimmer=0.05)

# Expressive solo Ney-like melodic motifs for each Makam Act!
def add_note(t0, dur, step, amp, pan=0.0):
    s0 = int(t0 * SR)
    s1 = min(N, int((t0 + dur) * SR))
    if s1 <= s0:
        return
    tt = np.arange(s1 - s0) / SR
    f = tet53(step)
    # Breath attack + gentle decay + organic microtonal vibrato
    env = (1.0 - np.exp(-tt * 7.5)) * np.exp(-tt * (1.8 / max(0.4, dur)))
    vib = 1.0 + 0.004 * np.sin(2 * np.pi * 4.8 * tt) * np.clip(tt * 2.5, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    # Breath-flute (Ney) overtone profile
    sig = 0.72 * np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph) + 0.03 * np.sin(5 * ph)
    L[s0:s1] += amp * env * sig * math.cos((pan + 1) * math.pi / 4)
    R[s0:s1] += amp * env * sig * math.sin((pan + 1) * math.pi / 4)

# Act 1 Rast melody (peaceful rising): 0 -> 9 -> 17 -> 22 -> 31
for t0, dur, st, p in [(0.8, 1.5, 31, -0.2), (2.1, 1.4, 40, 0.1), (3.4, 1.6, 48, 0.25), (4.8, 1.8, 53, 0.0)]:
    add_note(t0, dur, st, 0.18, p)

# Act 2 Hicaz lightning motif (dramatic 36 -> 31 -> 17 -> 5 -> 0 -> 17 -> 36!)
for t0, dur, st, p in [
    (7.0, 1.1, 53 + 17, -0.35), (8.0, 1.0, 53 + 5, 0.35), (8.9, 1.2, 53 + 0, -0.2),
    (10.0, 1.1, 53 + 17, 0.25), (11.0, 1.3, 53 + 36, -0.3), (12.2, 1.6, 53 + 31, 0.15)
]:
    add_note(t0, dur, st, 0.20, p)

# Act 3 Huzzam solitary descending sigh (fragile & quiet during Tomsk Blackout)
for t0, dur, st, p in [(14.6, 2.2, 53 + 8, -0.15), (16.8, 2.4, 53 + 0, 0.15), (19.0, 2.2, 30, 0.0)]:
    add_note(t0, dur, st, 0.13, p)

# Act 4 Rast radiant rising resolution (hope & clarity)
for t0, dur, st, p in [(21.4, 1.6, 31, -0.2), (22.8, 1.6, 40, 0.2), (24.2, 2.0, 53, 0.0), (25.6, 2.4, 53 + 17, 0.1)]:
    add_note(t0, dur, st, 0.19, p)

# Riemann-Zero Hilbert Stereo Shimmer (gamma_1..gamma_5 scaled to luminous harmonic register)
RIEMANN_GAMMA = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351]
SCHUMANN_HZ = [7.83, 14.3, 20.8, 27.3, 33.8]
rz_raw = np.zeros(N, dtype=np.float64)
for k, gk in enumerate(RIEMANN_GAMMA):
    f_rz = gk * 32.0
    beat = abs(SCHUMANN_HZ[k] - gk)
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * max(0.25, beat) * t)
    rz_raw += (0.015 + 0.065 * modes[k]) * mod * (0.25 + 0.75 * (e1 + e2 + e4)) * np.sin(2 * np.pi * f_rz * t)

analytic = hilbert(rz_raw)
L += 0.55 * np.real(analytic)
R += 0.55 * np.imag(analytic)

# Earth / Cumiana 7.83 Hz Heartbeat (emerges softly in Act 3, blooms warmly in Act 4!)
hb_rate = 7.83 / 8.0  # 58.7 BPM resting Earth pulse
bp = (t * hb_rate) % 1.0
th1 = np.exp(-((bp - 0.08) / 0.032) ** 2)
th2 = 0.65 * np.exp(-((bp - 0.22) / 0.038) ** 2)
hb_amp = (th1 + th2) * (0.08 * e1 + 0.14 * e2 + 0.45 * e3 + 0.65 * e4)
hb_sig = np.sin(2 * np.pi * (F0 * 0.25) * t) + 0.35 * np.sin(2 * np.pi * (F0 * 0.5) * t)
L += 0.32 * hb_amp * hb_sig
R += 0.32 * hb_amp * hb_sig

# Lush Cinema Stereo Reverb
taps_L = [(int(0.041 * SR), 0.24), (int(0.093 * SR), 0.17), (int(0.163 * SR), 0.12), (int(0.257 * SR), 0.08)]
taps_R = [(int(0.047 * SR), 0.24), (int(0.107 * SR), 0.17), (int(0.181 * SR), 0.12), (int(0.277 * SR), 0.08)]
wL, wR = np.copy(L), np.copy(R)
for dly, g in taps_L:
    wL[dly:] += g * R[:-dly]
for dly, g in taps_R:
    wR[dly:] += g * L[:-dly]

env_io = np.clip(t / 0.7, 0, 1) * np.clip((DUR - t) / 1.3, 0, 1)
wL *= env_io
wR *= env_io

stereo = np.stack([wL, wR], axis=1)
peak = np.max(np.abs(stereo)) + 1e-9
stereo = np.tanh((stereo / peak) * 1.45) / np.tanh(1.45) * 0.90
wavfile.write(OUT_WAV, SR, (stereo * 32767.0).astype(np.int16))
print("Saved multi-act Makam emotional soundtrack:", OUT_WAV)
