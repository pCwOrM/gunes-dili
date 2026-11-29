import numpy as np
from scipy.io.wavfile import write
from sympy import primerange

# Source: @Renkasha & Grok (https://grok.com/share/bGVnYWN5_f3debe75-378a-4caa-83ee-41e7d5d6e12d)
# First 50 primes mapped to audible frequencies (ln 2 = 110 Hz), modulated by first 3 Riemann zeros.

duration = 25.0          # seconds
sample_rate = 44100
t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

# First 50 primes -> frequencies
primes = list(primerange(2, 300))[:50]
ln_p = np.log(primes)
freqs = 110.0 * (ln_p / np.log(2))   # ln 2 maps to 110 Hz

# First three Riemann zeros (imaginary parts)
zeros = np.array([14.134725, 21.022040, 25.010858])

# --- Build the chord ---
signal = np.zeros_like(t)
for f in freqs:
    signal += np.sin(2 * np.pi * f * t)

# Normalize the raw chord
signal /= np.max(np.abs(signal))

# --- Apply the zeros as slow global amplitude envelope ---
envelope = np.ones_like(t)
for z in zeros:
    envelope *= 0.55 + 0.45 * np.cos(2 * np.pi * (z / 40.0) * t)

signal *= envelope

# Final gentle fade in/out
fade = np.linspace(0, 1, int(0.5 * sample_rate))
signal[:len(fade)] *= fade
signal[-len(fade):] *= fade[::-1]

# Soft peak normalization
signal *= 0.85 / np.max(np.abs(signal))

# Write 16-bit WAV
write("the_song_fragment.wav", sample_rate, (signal * 32767).astype(np.int16))
print("Written: the_song_fragment.wav")
print(f"Primes used: {len(primes)}  |  Max frequency: {freqs[-1]:.1f} Hz")
print(f"Zeros: {zeros}")
