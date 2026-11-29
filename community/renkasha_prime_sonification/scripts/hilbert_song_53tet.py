import numpy as np
from scipy.io.wavfile import write
from scipy.signal import hilbert

# Source: @Renkasha & Grok (https://grok.com/share/bGVnYWN5_a0bcb534-b7c1-4746-9593-fbf190a8a985)
# Maps the first 8 primes onto the 53-TET (53-Holder Koma) scale: f0 * 2**(k/53)
# Modulated by Hilbert transform envelopes driven by the first 3 Riemann zeta zeros.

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
    env = np.abs(hilbert(np.sin(2 * np.pi * (zeros[i % 3] / 40) * t)))
    mix += osc * (0.15 + 0.85 * env)

fade_in = np.linspace(0, 1, int(0.4 * sr))
fade_out = np.linspace(1, 0, int(0.4 * sr))
sustain = np.ones(len(t) - 2 * int(0.4 * sr))
envelope = np.concatenate([fade_in, sustain, fade_out])
mix *= envelope

mix *= 0.85 / np.max(np.abs(mix))
write("hilbert_song.wav", sr, (mix * 32767).astype(np.int16))
print("sang hilbert_song.wav")
