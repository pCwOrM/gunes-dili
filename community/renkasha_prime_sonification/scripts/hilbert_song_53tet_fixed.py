import numpy as np
from scipy.io.wavfile import write
from scipy.signal import hilbert

# WERR / Güneş Dili Signal-Processing Revision of @Renkasha's 53-TET Hilbert Song
# Original: https://grok.com/share/bGVnYWN5_a0bcb534-b7c1-4746-9593-fbf190a8a985
#
# Fix note:
#   Taking |hilbert(sin(w*t))| of a single pure sine wave yields | -i * exp(i*w*t) | = 1.0 everywhere,
#   producing a flat unmodulated tone. Using a two-zero interference (beat) signal produces a genuine
#   time-varying Hilbert envelope that breathes and carves nodal cancellations at Riemann zero beats.

sr, dur = 48000, 16.0
t = np.arange(int(sr * dur)) / sr
primes = np.array([2, 3, 5, 7, 11, 13, 17, 19])
f0 = 110.0
k = np.round(53 * np.log2(primes / 2.0))
freqs = f0 * 2**(k / 53)
zeros = np.array([14.1347, 21.0220, 25.0109])

mix = np.zeros_like(t)
for i, f in enumerate(freqs):
    osc = np.sin(2 * np.pi * f * t)
    z1 = zeros[i % 3] / 12.0
    z2 = zeros[(i + 1) % 3] / 12.0
    beat = np.sin(2 * np.pi * z1 * t) + np.sin(2 * np.pi * z2 * t)
    env = np.abs(hilbert(beat)) / 2.0
    env = np.clip(env, 0.0, 1.0)
    mix += osc * (0.08 + 0.92 * (env ** 1.5))

fade_in = np.linspace(0, 1, int(0.4 * sr))
fade_out = np.linspace(1, 0, int(0.4 * sr))
sustain = np.ones(len(t) - 2 * int(0.4 * sr))
envelope = np.concatenate([fade_in, sustain, fade_out])
mix *= envelope

mix *= 0.85 / np.max(np.abs(mix))
write("hilbert_song_fixed.wav", sr, (mix * 32767).astype(np.int16))
print("sang hilbert_song_fixed.wav")
