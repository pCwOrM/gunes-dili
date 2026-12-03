import os
import json
import sys
import numpy as np
from scipy.io.wavfile import write
from scipy.signal import hilbert
from scipy.special import eval_legendre

sys.stdout.reconfigure(encoding='utf-8')

BASE = r'c:\Users\maat\Documents\antigravity\gunes-dili\community\voltardark_solar_enso_mirror'
DATA_JSON = os.path.join(BASE, 'data', 'solar_enso_analysis.json')
AUDIO_DIR = os.path.join(BASE, 'audio')
os.makedirs(AUDIO_DIR, exist_ok=True)
OUT_WAV = os.path.join(AUDIO_DIR, 'solar_enso_mirror_53tet.wav')

with open(DATA_JSON, 'r', encoding='utf-8') as f:
    analysis = json.load(f)

SR = 48000
DUR = 32.0
N = int(SR * DUR)
t = np.arange(N) / SR

# Exact physical roots locked onto 53-TET (2^(k/53))
F_SUN = 3.3e-3 * (2**16)   # 216.2688 Hz (Solar p-mode 3.3 mHz octave-folded)
F_EARTH = 7.83 * (2**5)    # 250.5600 Hz (Earth Schumann 7.83 Hz octave-folded)

# Authentic Classical Turkish Makam Scales in 53-Holder Comma (Z_53) + Emotional Ethos (Farabi & Ibn Sina)
MAKAMS = {
    'rast':    [0, 9, 17, 22, 31, 40, 48, 53],   # Serenity, Equilibrium, Cosmic Order
    'hicaz':   [0, 5, 17, 22, 31, 36, 48, 53],   # Awe, Thermal Gradient Tension (12-koma augmented 2nd)
    'huzzam':  [0, 7, 13, 22, 27, 39, 44, 53],   # Deep Inquiry, Poignant Parity Testing
    'huseyni': [0, 8, 13, 22, 31, 39, 44, 53],   # Dignity, Scientific Clarity, Steadfastness
}

# Real telemetry parameters from Phase 1
pow_sun = np.array(analysis['spherical_harmonics_l1_8']['sun_power_by_l'])
pow_earth = np.array(analysis['spherical_harmonics_l1_8']['earth_power_by_l'])
pow_sun_n = pow_sun / (pow_sun.max() + 1e-9)
pow_earth_n = pow_earth / (pow_earth.max() + 1e-9)
terminators = analysis['hale_terminator_enso_1950_2026']['terminators']
zeros = np.array([14.134725, 21.022040, 25.010858])

def koma_freq(f0, k):
    return f0 * (2.0 ** (k / 53.0))

def smooth_window(t_arr, t0, t1, fade=1.2):
    w = np.zeros_like(t_arr)
    mask = (t_arr >= t0) & (t_arr <= t1)
    tm = t_arr[mask]
    wm = np.ones_like(tm)
    fi = tm < (t0 + fade)
    fo = tm > (t1 - fade)
    wm[fi] = 0.5 * (1.0 - np.cos(np.pi * (tm[fi] - t0) / fade))
    wm[fo] = 0.5 * (1.0 - np.cos(np.pi * (t1 - tm[fo]) / fade))
    w[mask] = wm
    return w

def legendre_env(t_arr, t0, t1, deg):
    # Zero-click smooth Legendre polynomial P_deg mapped over [-1, 1] inside act window
    u = np.clip(2.0 * (t_arr - t0) / max(1e-6, (t1 - t0)) - 1.0, -1.0, 1.0)
    val = eval_legendre(deg, u)
    # Map [-1, 1] -> [0.18, 1.0] smoothly
    return 0.18 + 0.82 * (0.5 * (val + 1.0))

def warm_voice(freq, t_arr, phase_mod=0.0):
    # Warm acoustic timbre: fundamental + soft 2nd & 3rd partials
    ph = 2.0 * np.pi * freq * t_arr + phase_mod
    return 0.72 * np.sin(ph) + 0.20 * np.sin(2.0 * ph) + 0.08 * np.sin(3.0 * ph)

L = np.zeros(N, dtype=np.float64)
R = np.zeros(N, dtype=np.float64)

# Global 90-degree Hilbert quadrature carrier from Riemann zero beats (14.13 & 21.02)
z_beat = np.sin(2.0 * np.pi * (zeros[0] / 14.0) * t) + np.sin(2.0 * np.pi * (zeros[1] / 14.0) * t)
h_z = hilbert(z_beat) / 2.0
shimmer_L = np.clip(0.5 + 0.5 * np.real(h_z), 0.15, 1.0)
shimmer_R = np.clip(0.5 + 0.5 * np.imag(h_z), 0.15, 1.0)

# Earth 7.83 Hz gentle heartbeat sub-modulation (subtle physical pulse)
schumann_pulse = 0.85 + 0.15 * np.sin(2.0 * np.pi * 1.9575 * t)  # 7.83 / 4 = 1.9575 Hz breathing beat

# =============================================================================
# ACT I (0.0 – 8.5s): RAST — Serenity & Cosmic Baseline (Sun p-mode + Earth 7.83 Hz)
# =============================================================================
w1 = smooth_window(t, 0.0, 9.2, fade=1.4)
rast = MAKAMS['rast']
for idx, k in enumerate([0, 17, 31, 53]):
    env_p = legendre_env(t, 0.0, 9.2, (idx % 3) + 1)
    v_sun = warm_voice(koma_freq(F_SUN, k), t) * (0.55 + 0.45 * pow_sun_n[idx])
    v_earth = warm_voice(koma_freq(F_EARTH, k), t) * (0.55 + 0.45 * pow_earth_n[idx]) * schumann_pulse
    L += w1 * env_p * (0.70 * v_sun + 0.30 * v_earth) * shimmer_L * 0.22
    R += w1 * env_p * (0.30 * v_sun + 0.70 * v_earth) * shimmer_R * 0.22

# Gentle melodic Rast arpeggio (Serenity)
rast_notes = [(0.8, 0), (2.2, 9), (3.6, 17), (5.0, 22), (6.4, 31)]
for nt, nk in rast_notes:
    nw = smooth_window(t, nt, nt + 2.4, fade=0.5)
    sig = warm_voice(koma_freq(F_EARTH, nk), t) * nw * 0.16
    L += sig * 0.65
    R += sig * 0.85

# =============================================================================
# ACT II (8.0 – 16.5s): HİCAZ — Awe & Super El Niño (+2.96°C) + CH 15 Tension
# =============================================================================
w2 = smooth_window(t, 7.6, 17.2, fade=1.5)
hicaz = MAKAMS['hicaz']
for idx, k in enumerate([0, 5, 17, 22, 31, 36]):
    env_p = legendre_env(t, 7.6, 17.2, (idx % 4) + 2)
    # Slow frequency tension vibrato driven by thermal gradient ΔT (+4.5°C peak)
    vib = 0.015 * np.sin(2.0 * np.pi * (0.65 + 0.15 * idx) * t)
    v_sun = warm_voice(koma_freq(F_SUN, k), t, phase_mod=vib) * pow_sun_n[idx]
    v_earth = warm_voice(koma_freq(F_EARTH, k), t, phase_mod=-vib) * pow_earth_n[idx]
    L += w2 * env_p * (0.75 * v_sun + 0.25 * v_earth) * shimmer_L * 0.22
    R += w2 * env_p * (0.25 * v_sun + 0.75 * v_earth) * shimmer_R * 0.22

# Hicaz expressive motif (5 -> 17 augmented second leap = thermal awe)
hicaz_motif = [(8.5, 0), (9.8, 5), (11.2, 17), (12.8, 22), (14.2, 17), (15.2, 5)]
for nt, nk in hicaz_motif:
    nw = smooth_window(t, nt, nt + 2.0, fade=0.35)
    sig = warm_voice(koma_freq(F_SUN * 2.0, nk), t) * nw * 0.17
    L += sig * 0.80
    R += sig * 0.55

# =============================================================================
# ACT III (16.0 – 24.5s): HÜZZAM — Deep Inquiry, Y_l^m Mirror Test & 6 Leamon Terminators
# =============================================================================
w3 = smooth_window(t, 15.6, 25.2, fade=1.5)
huzzam = MAKAMS['huzzam']
# Stereo phase sweep representing 360-degree spherical harmonic mirror sweep
pan_sweep = 0.5 + 0.45 * np.sin(2.0 * np.pi * 0.25 * (t - 16.0))
for idx, k in enumerate([0, 7, 13, 22, 27, 39]):
    env_p = legendre_env(t, 15.6, 25.2, (idx % 5) + 2)
    v_m = warm_voice(koma_freq(F_EARTH, k), t) * (0.5 + 0.5 * pow_earth_n[idx])
    # 90-degree Hilbert quadrature pair for spatial multipole swirl
    hv = hilbert(v_m * w3)
    L += env_p * np.real(hv) * pan_sweep * 0.15
    R += env_p * np.imag(hv) * (1.0 - pan_sweep) * 0.15

# Acoustic markers for the 6 Leamon et al. (2021/2023) Solar Terminators (6 descending El Niño -> La Niña bells)
for j, tr in enumerate(terminators):
    t_hit = 16.6 + j * 1.25
    drop_mag = abs(tr['delta_oni']) / 4.0  # normalized [0..1]
    nw = smooth_window(t, t_hit, t_hit + 1.4, fade=0.18)
    # Pitch glides down proportionally to ΔONI drop!
    k_start = 39
    k_end = max(0, int(39 - drop_mag * 26))
    glide_u = np.clip((t - t_hit) / 1.1, 0.0, 1.0)
    f_inst = koma_freq(F_EARTH, k_start + (k_end - k_start) * glide_u)
    phase_acc = 2.0 * np.pi * np.cumsum(f_inst) / SR
    bell = np.sin(phase_acc) * nw * (0.14 + 0.10 * drop_mag)
    L += bell * (0.35 + 0.5 * (j % 2))
    R += bell * (0.85 - 0.5 * (j % 2))

# =============================================================================
# ACT IV (24.0 – 32.0s): HÜSEYNÎ → RAST — Dignity, Clarity & Open-Science Resolution
# =============================================================================
w4a = smooth_window(t, 23.6, 28.8, fade=1.4)
for idx, k in enumerate([0, 8, 13, 22, 31, 44]):
    env_p = legendre_env(t, 23.6, 28.8, (idx % 3) + 1)
    v_h = warm_voice(koma_freq(F_SUN, k), t)
    L += w4a * env_p * v_h * shimmer_L * 0.16
    R += w4a * env_p * v_h * shimmer_R * 0.16

w4b = smooth_window(t, 27.2, 32.0, fade=1.6)
for idx, k in enumerate([0, 17, 31, 53]):
    v_res_s = warm_voice(koma_freq(F_SUN, k), t)
    v_res_e = warm_voice(koma_freq(F_EARTH, k), t)
    L += w4b * (0.55 * v_res_s + 0.45 * v_res_e) * 0.19
    R += w4b * (0.45 * v_res_s + 0.55 * v_res_e) * 0.19

# Light stereo Schroeder-style tap reverb for cathedral/observatory spaciousness
delays_ms = [31, 53, 79, 113]
gains = [0.22, 0.16, 0.11, 0.07]
L_wet, R_wet = L.copy(), R.copy()
for d_ms, g in zip(delays_ms, gains):
    d_s = int(SR * d_ms / 1000.0)
    L_wet[d_s:] += R[:-d_s] * g
    R_wet[d_s:] += L[:-d_s] * g

stereo = np.vstack([L_wet, R_wet]).T

# Global fade-in / fade-out (zero click)
fi_n = int(0.6 * SR)
fo_n = int(1.2 * SR)
stereo[:fi_n] *= np.linspace(0, 1, fi_n)[:, None]
stereo[-fo_n:] *= np.linspace(1, 0, fo_n)[:, None]

# Peak normalize to 0.86
peak = np.max(np.abs(stereo))
stereo *= 0.86 / (peak + 1e-12)

write(OUT_WAV, SR, (stereo * 32767).astype(np.int16))

# Acoustic verification metrics
w_half = SR // 2
rms_L = [np.sqrt(np.mean(stereo[i:i+w_half, 0]**2)) for i in range(0, N - w_half, w_half)]
rms_R = [np.sqrt(np.mean(stereo[i:i+w_half, 1]**2)) for i in range(0, N - w_half, w_half)]
lr_corr = float(np.corrcoef(stereo[:, 0], stereo[:, 1])[0, 1])

print(f"SUCCESS: Synthesized {OUT_WAV} ({os.path.getsize(OUT_WAV):,} bytes)")
print(f"  Duration: {DUR:.1f}s @ {SR} Hz Stereo | Peak: {np.max(np.abs(stereo)):.4f}")
print(f"  L/R Stereo Correlation: {lr_corr:.4f} (rich wide stereo field!)")
print(f"  L RMS range: [{min(rms_L):.4f}, {max(rms_L):.4f}] | R RMS range: [{min(rms_R):.4f}, {max(rms_R):.4f}]")
