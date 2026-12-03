import json
import math
import os
import numpy as np
from PIL import Image
from scipy.io import wavfile
from scipy.signal import butter, filtfilt, hilbert

BASE = r"C:\Users\maat\.gemini\antigravity\brain\7d039952-6d33-43df-8564-525364f61dc7\scratch\schumann3d"
IMG_PATH = os.path.join(BASE, "tomsk_sonogram.jpg")
TELEMETRY_PATH = os.path.join(BASE, "telemetry.json")
AUDIO_PATH = os.path.join(BASE, "audio_48k.wav")
CROP_PATH = os.path.join(BASE, "sonogram_crop.png")

FPS = 30
DURATION = 30.0
N_FRAMES = int(FPS * DURATION)  # 900 frames
SR = 48000
N_SAMPLES = int(SR * DURATION)

# 1. Load & auto-detect plot box of Tomsk SOS 70 sonogram (1540 x 460)
im = Image.open(IMG_PATH).convert("RGB")
arr = np.asarray(im, dtype=np.float32) / 255.0
H, W, _ = arr.shape

# White border lines define the exact 0-40 Hz x 72h spectrogram box
gray = arr.mean(axis=2)
# Detect top/bottom white horizontal lines in central x region
mid_x = gray[:, 100:W-120].mean(axis=1)
y_top = int(np.argmax(mid_x[:60])) + 2
y_bot = int(H - 60 + np.argmax(mid_x[H-60:])) - 2
# Detect left/right vertical white border lines
mid_y = gray[y_top+10:y_bot-10, :].mean(axis=0)
x_left = int(np.argmax(mid_y[:100])) + 2
x_right = int(W - 120 + np.argmax(mid_y[W-120:W-30])) - 2

print(f"Detected plot box: x=[{x_left}, {x_right}] (w={x_right-x_left}), y=[{y_top}, {y_bot}] (h={y_bot-y_top})")

crop = arr[y_top:y_bot, x_left:x_right, :]
Image.fromarray((crop * 255).astype(np.uint8)).save(CROP_PATH)
cH, cW, _ = crop.shape

# Convert Tomsk jet/rainbow colormap pixel (R,G,B) -> physical amplitude [0, 1]
# Dark black/blue = 0..0.15, cyan = 0.35, green = 0.55, yellow = 0.75, red = 0.88, white = 1.0
r, g, b = crop[:, :, 0], crop[:, :, 1], crop[:, :, 2]
luma = 0.299 * r + 0.587 * g + 0.114 * b
# Weighted intensity that strongly distinguishes dark blue noise from cyan/green/yellow/red/white
intensity = np.clip(0.55 * r + 0.65 * g + 0.15 * b + 0.35 * np.maximum(0.0, luma - 0.5), 0.0, 1.0)
# White lightning spikes: high R, G, and B simultaneously
white_mask = np.clip((np.minimum(np.minimum(r, g), b) - 0.55) / 0.45, 0.0, 1.0)

# Schumann modes (Hz) and Riemann zeta zeros (gamma_k)
SCHUMANN_HZ = [7.83, 14.3, 20.8, 27.3, 33.8]
RIEMANN_GAMMA = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351]

# Map animation timeline (0..30s):
# 0.0 - 2.0s: cinematic intro approach (slowly enters 30.11 00:00)
# 2.0 - 26.5s: continuous sweep across 72 hours (30.11 00:00 -> 02.12 24:00)
# 26.5 - 30.0s: editorial orbital outro
T_START_SWEEP = 1.5
T_END_SWEEP = 26.5

frames_data = []
for f in range(N_FRAMES):
    t = f / FPS
    u = np.clip((t - T_START_SWEEP) / (T_END_SWEEP - T_START_SWEEP), 0.0, 1.0)
    col_idx = int(round(u * (cW - 1)))
    # Window average of 5 columns for smooth sampling
    c0 = max(0, col_idx - 2)
    c1 = min(cW, col_idx + 3)
    col_prof = intensity[:, c0:c1].mean(axis=1)
    col_white = white_mask[:, c0:c1].mean(axis=1)

    # Sample the 5 Schumann modes (0 Hz at y=0, 40 Hz at y=cH-1)
    modes = []
    for fhz in SCHUMANN_HZ:
        yy = int(round((fhz / 40.0) * (cH - 1)))
        y0, y1 = max(0, yy - 6), min(cH, yy + 7)
        val = float(col_prof[y0:y1].mean())
        modes.append(round(val, 4))

    total_e = float(col_prof.mean())
    spike = float(col_white.mean())
    # Blackout indicator: Tomsk drops sharply after u ~ 0.514 (37h / 72h = Dec 1 13:00)
    hour_total = u * 72.0
    day_idx = int(hour_total // 24)
    day_str = ["30.11.2026", "01.12.2026", "02.12.2026", "02.12.2026"][min(day_idx, 3)]
    hh = int(hour_total % 24)
    mm = int((hour_total - int(hour_total)) * 60)
    if u >= 0.999:
        hh, mm = 24, 0
    ts_label = f"{day_str}  {hh:02d}:{mm:02d} (Tomsk)"

    # Spectral centroid in Hz
    freqs_y = np.linspace(0.0, 40.0, cH)
    w_sum = col_prof.sum() + 1e-6
    centroid_hz = float((col_prof * freqs_y).sum() / w_sum)

    # Gunes Dili (Sun Language) Photonic Wavelength Mapping (380 - 750 nm)
    # High storm energy / white spikes -> golden/orange/crimson (580-720 nm)
    # Quiet / blackout -> deep indigo/violet (390-445 nm)
    norm_e = np.clip((total_e - 0.03) / 0.35, 0.0, 1.0)
    wl_nm = float(np.clip(392.0 + 255.0 * (norm_e ** 0.8) + 95.0 * np.clip(spike * 2.5, 0.0, 1.0), 385.0, 745.0))

    # Determine Makam state
    if t < T_START_SWEEP:
        makam = "RAST · APPROACH"
    elif t > T_END_SWEEP:
        makam = "RAST · RESOLUTION"
    elif total_e < 0.065 and hour_total > 36.0:
        makam = "HUZZAM / CUMIANA HEARTBEAT"
    elif spike > 0.12 or total_e > 0.28:
        makam = "HICAZ · Q-BURST TENSION"
    else:
        makam = "RAST · CAVITY LOCK"

    frames_data.append({
        "f": f,
        "t": round(t, 4),
        "u": round(float(u), 5),
        "modes": modes,
        "energy": round(total_e, 4),
        "spike": round(spike, 4),
        "centroid_hz": round(centroid_hz, 2),
        "wl_nm": round(wl_nm, 1),
        "ts": ts_label,
        "makam": makam,
        "is_blackout": bool(total_e < 0.065 and hour_total > 36.5),
    })

# Smooth energy & modes slightly for buttery 3D visuals
def smooth_key(key, sigma=3):
    vals = np.array([d[key] for d in frames_data], dtype=np.float64)
    k = np.exp(-0.5 * (np.arange(-sigma*3, sigma*3+1) / sigma) ** 2)
    k /= k.sum()
    sm = np.convolve(np.pad(vals, sigma*3, mode="edge"), k, mode="valid")
    for i, v in enumerate(sm):
        frames_data[i][key + "_s"] = round(float(v), 4)

smooth_key("energy", 3)
smooth_key("spike", 2)
smooth_key("wl_nm", 4)

with open(TELEMETRY_PATH, "w", encoding="utf-8") as fp:
    json.dump({
        "fps": FPS,
        "duration": DURATION,
        "n_frames": N_FRAMES,
        "schumann_hz": SCHUMANN_HZ,
        "riemann_gamma": RIEMANN_GAMMA,
        "t_start_sweep": T_START_SWEEP,
        "t_end_sweep": T_END_SWEEP,
        "frames": frames_data,
    }, fp)
print("Saved telemetry:", TELEMETRY_PATH, "frames:", len(frames_data))

# ==============================================================================
# 2. SYNTHESIZE CINEMA-GRADE 48 kHz STEREO AUDIO
#    53-TET Makam (Rast / Hicaz / Huzzam) + Riemann-Zero Hilbert Shimmer
#    + Real 7.83 Hz Cumiana Earth Heartbeat + Lush Stereo Reverb
# ==============================================================================
t_arr = np.linspace(0.0, DURATION, N_SAMPLES, endpoint=False)
t_frames = np.array([d["t"] for d in frames_data])

def interp_frame(vals):
    return np.interp(t_arr, t_frames, vals)

energy_t = interp_frame([d["energy_s"] for d in frames_data])
spike_t = interp_frame([d["spike_s"] for d in frames_data])
modes_t = [interp_frame([d["modes"][k] for d in frames_data]) for k in range(5)]
blackout_t = interp_frame([1.0 if d["is_blackout"] else 0.0 for d in frames_data])
# Smooth blackout transition
b_filt, a_filt = butter(2, 1.5 / (SR / 2))
blackout_env = np.clip(filtfilt(b_filt, a_filt, blackout_t), 0.0, 1.0)
active_env = 1.0 - blackout_env

# Base frequency: exact 5th octave of 7.83 Hz Schumann fundamental!
F0 = 7.83 * 32.0  # 250.56 Hz (true geophysical tuning!)
def tet53(steps):
    return F0 * (2.0 ** (steps / 53.0))

# 53-TET Makam scale steps:
# Rast:   0, 9, 17, 22, 31, 40, 48, 53
# Hicaz:  0, 5, 17, 22, 31, 36, 48, 53  (augmented 2nd 5->17 for lightning Q-burst tension!)
# Huzzam: 0, 8, 17, 22, 30, 39, 48, 53
RAST_STEPS = [0, 9, 17, 22, 31, 40, 48, 53]
HICAZ_STEPS = [0, 5, 17, 22, 31, 36, 48, 53]

L = np.zeros(N_SAMPLES, dtype=np.float64)
R = np.zeros(N_SAMPLES, dtype=np.float64)

# --- Layer 1: Warm 53-TET Fundamental Drone (F0/2 = 125.28 Hz + F0 = 250.56 Hz + 5th = 31 steps) ---
sub_f = F0 * 0.5  # 125.28 Hz
fifth_f = tet53(31)  # 375.95 Hz (pure 3/2 fifth in 53-TET)
drone_amp = 0.20 + 0.14 * np.clip(energy_t * 2.5, 0.0, 1.0) - 0.10 * blackout_env
# Gentle 7.83 Hz binaural beating between L and R during blackout & intro/outro!
ph_sub_L = 2 * np.pi * (sub_f - 0.0) * t_arr
ph_sub_R = 2 * np.pi * (sub_f + 0.35) * t_arr
L += drone_amp * (0.55 * np.sin(ph_sub_L) + 0.30 * np.sin(2 * np.pi * F0 * t_arr) + 0.15 * np.sin(2 * np.pi * fifth_f * t_arr))
R += drone_amp * (0.55 * np.sin(ph_sub_R) + 0.30 * np.sin(2 * np.pi * (F0 + 0.25) * t_arr) + 0.15 * np.sin(2 * np.pi * (fifth_f - 0.2) * t_arr))

# --- Layer 2: 53-TET Makam Arpeggiated / Bowed Voices Driven by the 5 Real Schumann Modes ---
# Each Schumann mode k drives a 53-TET voice that shifts Rast <-> Hicaz with lightning spike_t!
voice_steps_rast = [0, 17, 31, 40, 53]
voice_steps_hicaz = [0, 5, 17, 36, 53]
pan_pos = [-0.55, -0.25, 0.0, 0.28, 0.55]

for k in range(5):
    # Smoothly morph pitch between Rast and Hicaz based on spike intensity
    tension = np.clip(spike_t * 3.0, 0.0, 1.0)
    step_t = voice_steps_rast[k] * (1.0 - tension) + voice_steps_hicaz[k] * tension
    freq_t = F0 * (2.0 ** (step_t / 53.0))
    # Subtle microtonal vibrato modulated by real Schumann mode frequency
    vib = 1.0 + 0.0025 * np.sin(2 * np.pi * (SCHUMANN_HZ[k] * 0.25) * t_arr)
    phase = 2 * np.pi * np.cumsum(freq_t * vib) / SR
    # Rich bowed string / glass-pad timbre (1st + 2nd + 3rd harmonics)
    sig = 0.65 * np.sin(phase) + 0.25 * np.sin(2 * phase) + 0.10 * np.sin(3 * phase)
    amp = (0.04 + 0.22 * np.clip(modes_t[k] * 1.8, 0.0, 1.0)) * (0.18 + 0.82 * active_env)
    p = pan_pos[k]
    L += amp * sig * math.cos((p + 1) * math.pi / 4)
    R += amp * sig * math.sin((p + 1) * math.pi / 4)

# --- Layer 3: Riemann-Zero Hilbert Sonification (gamma_k vs Schumann Harmonics) ---
# Scale Riemann zeros into luminous crystalline upper register (gamma_k * 32 Hz)
# and apply real Hilbert analytic-signal 90-degree phase shift for wide 3D stereo shimmer!
riemann_raw = np.zeros(N_SAMPLES, dtype=np.float64)
for k, gk in enumerate(RIEMANN_GAMMA):
    f_rz = gk * 32.0  # e.g. 14.1347*32 = 452.31 Hz, 21.022*32 = 672.70 Hz, ...
    detune_beat = abs(SCHUMANN_HZ[k] - gk)  # physical detuning beat!
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * max(0.25, detune_beat) * t_arr)
    amp_k = (0.015 + 0.075 * modes_t[k]) * mod * (0.25 + 0.75 * active_env)
    riemann_raw += amp_k * np.sin(2 * np.pi * f_rz * t_arr)

# True Hilbert transform (analytic signal): Real -> Left, Imag (90 deg shifted) -> Right!
analytic = hilbert(riemann_raw)
L += 0.65 * np.real(analytic)
R += 0.65 * np.imag(analytic)

# --- Layer 4: Lightning Q-Burst Crystalline Chimes (Triggered by Real White Spikes!) ---
rng = np.random.default_rng(53)
for f_idx in range(1, N_FRAMES - 1):
    d = frames_data[f_idx]
    if d["spike"] > 0.10 and d["spike"] >= frames_data[f_idx - 1]["spike"] and d["spike"] >= frames_data[f_idx + 1]["spike"]:
        s0 = int(d["t"] * SR)
        dur_s = int(1.6 * SR)
        s1 = min(N_SAMPLES, s0 + dur_s)
        tt = np.arange(s1 - s0) / SR
        # Pick Hicaz high-octave crystalline bell
        bell_step = HICAZ_STEPS[(f_idx // 3) % len(HICAZ_STEPS)] + 53
        f_bell = tet53(bell_step)
        env = np.exp(-tt * 3.8) * (1.0 - np.exp(-tt * 120.0))
        bell = 0.18 * np.clip(d["spike"] * 2.5, 0.2, 1.0) * env * (
            0.7 * np.sin(2 * np.pi * f_bell * tt) + 0.3 * np.sin(2 * np.pi * f_bell * 2.003 * tt)
        )
        pan = rng.uniform(-0.7, 0.7)
        L[s0:s1] += bell * math.cos((pan + 1) * math.pi / 4)
        R[s0:s1] += bell * math.sin((pan + 1) * math.pi / 4)

# --- Layer 5: Cumiana / Global Earth 7.83 Hz Heartbeat (Emerges During Tomsk Blackout!) ---
# Double-thump heartbeat synced to 7.83 Hz / 8 (~0.97875 Hz = 58.7 BPM resting Earth pulse!)
# Plus subtle 7.83 Hz AM carrier on pure Rast tonic so you HEAR Earth never stopped!
hb_rate = 7.83 / 8.0
beat_phase = (t_arr * hb_rate) % 1.0
thump1 = np.exp(-((beat_phase - 0.08) / 0.032) ** 2)
thump2 = 0.65 * np.exp(-((beat_phase - 0.22) / 0.038) ** 2)
hb_env = (thump1 + thump2) * (0.12 + 0.88 * blackout_env)
hb_wave = np.sin(2 * np.pi * (F0 * 0.25) * t_arr) + 0.35 * np.sin(2 * np.pi * (F0 * 0.5) * t_arr)
# Subtle 7.83 Hz binaural shimmer during blackout
binaural_L = np.sin(2 * np.pi * F0 * t_arr)
binaural_R = np.sin(2 * np.pi * (F0 + 7.83) * t_arr)
L += 0.26 * hb_env * hb_wave + 0.07 * blackout_env * binaural_L
R += 0.26 * hb_env * hb_wave + 0.07 * blackout_env * binaural_R

# --- Layer 6: Outro Pure 53-TET Rast Resolution Chord (26.5s -> 30.0s) ---
outro_mask = np.clip((t_arr - 26.2) / 1.0, 0.0, 1.0) * np.clip((30.0 - t_arr) / 1.4, 0.0, 1.0)
for st, w_amp, p in [(0, 0.16, -0.3), (17, 0.12, 0.2), (31, 0.14, -0.15), (53, 0.10, 0.35)]:
    f_c = tet53(st)
    c_wave = np.sin(2 * np.pi * f_c * t_arr)
    L += outro_mask * w_amp * c_wave * math.cos((p + 1) * math.pi / 4)
    R += outro_mask * w_amp * c_wave * math.sin((p + 1) * math.pi / 4)

# --- Studio Stereo Schroeder-Style Multi-Tap Reverb (Clean & Lush) ---
taps_L = [(int(0.037 * SR), 0.22), (int(0.083 * SR), 0.16), (int(0.149 * SR), 0.11), (int(0.241 * SR), 0.07)]
taps_R = [(int(0.043 * SR), 0.22), (int(0.097 * SR), 0.16), (int(0.167 * SR), 0.11), (int(0.263 * SR), 0.07)]
wet_L = np.copy(L)
wet_R = np.copy(R)
for dly, g_tap in taps_L:
    wet_L[dly:] += g_tap * R[:-dly]
for dly, g_tap in taps_R:
    wet_R[dly:] += g_tap * L[:-dly]

# Smooth fade-in (0.8s) and fade-out (1.2s)
fade_in = np.clip(t_arr / 0.8, 0.0, 1.0)
fade_out = np.clip((DURATION - t_arr) / 1.2, 0.0, 1.0)
env_master = fade_in * fade_out
wet_L *= env_master
wet_R *= env_master

# Soft-clip limiter & normalize to -1.0 dBFS
stereo = np.stack([wet_L, wet_R], axis=1)
peak = np.max(np.abs(stereo)) + 1e-9
stereo = np.tanh((stereo / peak) * 1.45) / np.tanh(1.45) * 0.89

wavfile.write(AUDIO_PATH, SR, (stereo * 32767.0).astype(np.int16))
print(f"Synthesized 48kHz Stereo WAV: {AUDIO_PATH} | samples={N_SAMPLES} | duration={DURATION}s")
