import numpy as np
from scipy.io.wavfile import write
from sympy import primerange

# Source: @Renkasha (https://grok.com/share/bGVnYWN5_e09c45af-08a2-4977-8aed-c27ff977c935)
# 16-element linear stereo phased-array simulation of the 50-prime chord with Riemann-zero spatial nulls.

duration = 25.0          # seconds
sample_rate = 44100
t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

# First 50 primes -> frequencies (ln 2 = 110 Hz)
primes = list(primerange(2, 300))[:50]
freqs = 110.0 * (np.log(primes) / np.log(2))

# First three Riemann zeros (imaginary parts)
zeros = np.array([14.134725, 21.022040, 25.010858])

# --- Phased Array Geometry ---
num_elements = 16
element_spacing = 0.5    # half-wavelength spacing (d / lambda)
element_idx = np.arange(num_elements) - (num_elements - 1) / 2.0

# Continuous steering angle sweep: -60 deg to +60 deg over the 25s duration
steer_angle = np.deg2rad(60.0 * np.sin(2 * np.pi * (1.0 / duration) * t))

# Build stereo output (Left = -30 deg receiver, Right = +30 deg receiver)
left_beam = np.zeros_like(t)
right_beam = np.zeros_like(t)

# Arrival angles for left and right listening lobes
theta_L = np.deg2rad(-30.0)
theta_R = np.deg2rad(30.0)

for i, f in enumerate(freqs):
    osc = np.sin(2 * np.pi * f * t)
    z_mod = zeros[i % len(zeros)] / 40.0
    phase_shift = 2 * np.pi * element_spacing * (np.sin(steer_angle) + 0.35 * np.cos(2 * np.pi * z_mod * t))

    af_left = np.sum(np.cos(np.outer(element_idx, phase_shift - 2 * np.pi * element_spacing * np.sin(theta_L))), axis=0) / num_elements
    af_right = np.sum(np.cos(np.outer(element_idx, phase_shift - 2 * np.pi * element_spacing * np.sin(theta_R))), axis=0) / num_elements

    left_beam += osc * af_left
    right_beam += osc * af_right

stereo = np.vstack([left_beam, right_beam]).T

fade = np.linspace(0, 1, int(0.5 * sample_rate))
stereo[:len(fade)] *= fade[:, None]
stereo[-len(fade):] *= fade[::-1, None]

stereo *= 0.85 / np.max(np.abs(stereo))

write("the_song_phased_array.wav", sample_rate, (stereo * 32767).astype(np.int16))
print("Written: the_song_phased_array.wav (Stereo Phased Array)")
