# Community Showcase: Prime & Riemann Zero Sonification in 53-TET (`@Renkasha`)

> **Credit & Attribution:** Independent community work by **Joshua aka J.A.H ([`@Renkasha`](https://x.com/Renkasha))**  
> **Credited Source:** [`pcworm.github.io/gunes-dili/`](https://pcworm.github.io/gunes-dili/) (`@pCwOrM`)  
> **Original X Thread:**  
> 1. Root (Nov 26, 2026): [Stereo Phased Array Prime Sonification](https://x.com/Renkasha/status/2125984885303321044)  
> 2. Follow-up (Nov 28, 2026): [Hilbert & Multi-Layer Audio Synthesis](https://x.com/Renkasha/status/2126479999742177681)  
> 3. Attribution (Nov 29, 2026): [`"Need to credit @pCwOrM for the use of"` — Güneş Dili 53-Hölder Koma](https://x.com/Renkasha/status/2126839563662381091)
> 4. Community Shoutout (Dec 5, 2026): [`"Proud to create alongside @pCwOrM!"`](https://x.com/Renkasha/status/2129246611771691442)
> 5. WERR 53-TET Video Replies (Dec 6, 2026): [Sovereignitia Cycle 53-TET Reply](https://x.com/pCwOrM/status/2129373309515014286) · [Gamma Legendre Infinite 53-TET Reply](https://x.com/pCwOrM/status/2129374196249854081)

---

## Overview

In late November 2026, independent researcher **Joshua aka J.A.H (`@Renkasha`)** built a series of mathematical audio-sonification experiments exploring the **Riemann Hypothesis** and **Prime Number Distribution** ("The Song of the Primes").  

In the final stage of his experiment, `@Renkasha` bridged prime-logarithm frequencies and Riemann zeta zero modulations onto the **53-TET (53-Hölder Comma)** microtonal lattice documented in **Güneş Dili** (`f0 * 2**(k/53)`), and publicly credited `@pCwOrM` and the [Güneş Dili Portal](https://pcworm.github.io/gunes-dili/).

---

## Preserved Scripts & Artifacts (`scripts/`)

| Script | Generated Audio (`audio/`) | Description | Source Share |
| :--- | :--- | :--- | :--- |
| [`the_song_fragment.py`](scripts/the_song_fragment.py) | [`the_song_fragment.wav`](audio/the_song_fragment.wav) *(2.2 MB, Mono 44.1kHz)* | 50-prime Euler-product chord ($\ln 2 = 110\text{ Hz}$) with amplitude-cancellation envelopes at the first 3 Riemann zeros (`14.134725`, `21.022040`, `25.010858`) | [Grok Share 1](https://grok.com/share/bGVnYWN5_f3debe75-378a-4caa-83ee-41e7d5d6e12d) |
| [`the_song_phased_array.py`](scripts/the_song_phased_array.py) | [`the_song_phased_array.wav`](audio/the_song_phased_array.wav) *(4.4 MB, Stereo 44.1kHz)* | 16-element linear stereo phased-array beamforming simulation sweeping `-60°` to `+60°` while Riemann zeros steer spatial nulls | [Grok Share 2](https://grok.com/share/bGVnYWN5_e09c45af-08a2-4977-8aed-c27ff977c935) |
| [`hilbert_song_53tet.py`](scripts/hilbert_song_53tet.py) | [`hilbert_song.wav`](audio/hilbert_song.wav) *(1.5 MB, Mono 48kHz, Original)* | Maps the first 8 primes onto the **53-Hölder Comma (`53-TET`)** scale (`k = round(53 * log2(p/2))`, `f0 * 2**(k/53)`) — preserved verbatim from `@Renkasha`'s Grok share | [Grok Share 3](https://grok.com/share/bGVnYWN5_a0bcb534-b7c1-4746-9593-fbf190a8a985) |
| [`hilbert_song_53tet_fixed.py`](scripts/hilbert_song_53tet_fixed.py) | [`hilbert_song_fixed.wav`](audio/hilbert_song_fixed.wav) *(1.5 MB, Mono 48kHz, **WERR Revision**)* | **Signal-processing fix:** Replaces single-sine `|hilbert(sin(ωt))| ≡ 1.0` (which produced a flat tone, interior `std = 0.044`) with a two-zero beat interference envelope (`min = 0.00`, `max = 1.00`, `std = 0.3085`) so Riemann zero cancellations are audibly heard in `53-TET` | WERR / Güneş Dili Lab Revision |
| [`legendre_song_53tet_fixed.py`](scripts/legendre_song_53tet_fixed.py) | [`legendre_song_53tet_fixed.wav`](audio/legendre_song_53tet_fixed.wav) *(4.2 MB, Stereo 48kHz, **WERR Revision**)* | **Legendre & 53-TET Makam fix (Dec 3, 2026):** Replaces raw `[111..888]` integer multiples, dead `P0=1` / duplicate `55.5 Hz` drone, unused `hilbert` import, and `0.25`-offset click envelopes with a **53-TET Rast -> Hicaz -> Huseyni** progression anchored on `111 Hz`, zero-click ADSR x `|P_n(x)|` envelopes, true 90-deg `scipy.signal.hilbert` stereo multipoles (`P1-P5`), acoustic overtones, and stereo reverb | [Dec 3 Legendre Thread](https://x.com/Renkasha/status/2128253298318971344) |
| [`gamma_legendre_infinite_53tet_fixed.py`](scripts/gamma_legendre_infinite_53tet_fixed.py) | [`gamma_legendre_infinite_53tet_fixed.wav`](audio/gamma_legendre_infinite_53tet_fixed.wav) *(4.6 MB, Stereo 48kHz, **WERR Revision**)* | **Gamma Legendre Infinite fix (Dec 6, 2026):** Eliminates all 24 boundary step-clicks (`0.22 + 0.78*env`), removes dead `P0(x)=1` modulation and `27.75/40/48/55.5/74 Hz` sub-bass critical-band mud, and delivers a clean **40 Hz Gamma AM halo** over **53-TET Rast -> Hicaz -> Huseyni** + 90-deg Hilbert stereo multipoles (`P1..P5`) | [Dec 4 Original](https://x.com/renkasha/status/2128631985941913656) · [Dec 6 53-TET Reply](https://x.com/pCwOrM/status/2129374196249854081) |
| [`sovereignitia_cycle_53tet_fixed.py`](scripts/sovereignitia_cycle_53tet_fixed.py) | [`sovereignitia_cycle_53tet_fixed.wav`](audio/sovereignitia_cycle_53tet_fixed.wav) *(5.8 MB, Stereo 48kHz, **WERR Revision**)* | **Sovereignitia Cycle fix (Dec 6, 2026):** Replaces aliasing `square(duty=0.15)*1760Hz` click storms, broken `f(t)*t` chirp phase-reset jumps, unfiltered `sawtooth` pulses, and the 4-way tuning clash with band-limited 53-TET kanun/ney/cello voices, exact `cumsum` phase-integrated sweeps, and **Golden Ratio $\phi \approx 37/53$ comma lock** (`~4.5 cents`) across 4 Makam acts | [Dec 5 Original](https://x.com/renkasha/status/2129015076136849700) · [Dec 6 53-TET Reply](https://x.com/pCwOrM/status/2129373309515014286) |

For the full archived Grok dialogues—including the **educational** and **low-vision mathematician accessibility** applications and the holographic primon-gas notes—see [`grok_conversation_archive.md`](grok_conversation_archive.md).

### Audio-Visual Showcases
* **720p Sovereignitia Cycle 53-TET Planetary Heat Engine Video (30s, H.264 + 48 kHz Stereo AAC):** [`audio/sovereignitia_cycle_53tet_showcase.mp4`](audio/sovereignitia_cycle_53tet_showcase.mp4) *(10.6 MB: Hot Solar & Cold Earth reservoirs, plasma streams, 53-Holder Comma dial with $\phi = 37/53$ lock, and live 90-deg Hilbert Lissajous orbit)*
* **720p Gamma Legendre Infinite 53-TET & 40 Hz AM Stereo Video (24s, H.264 + 48 kHz Stereo AAC):** [`audio/gamma_legendre_infinite_53tet_showcase.mp4`](audio/gamma_legendre_infinite_53tet_showcase.mp4) *(6.7 MB: live $P_1(x)\dots P_6(x)$ multipole envelopes, 53-TET dial, and 40 Hz Gamma AM halo)*
* **720p Legendre x 53-TET x Hilbert Stereo Video (22s, H.264 + 48 kHz Stereo AAC):** [`audio/legendre_song_53tet_showcase.mp4`](audio/legendre_song_53tet_showcase.mp4) *(2.32 MB: renders the 53-Holder Comma Dial, 90-deg Hilbert Lissajous orbit, and live Legendre $P_1(x)\dots P_6(x)$ envelopes)*
* **720p Audio-Reactive MP4 Video (16s, H.264 + AAC):** [`audio/hilbert_song_fixed_showcase.mp4`](audio/hilbert_song_fixed_showcase.mp4) *(6.88 MB: renders the `Z_53` 53-Holder Comma Mandala, circular audio oscilloscope, and live Riemann-zero Hilbert envelope)*
* **Interactive Web Audio Visualizer (Live on GitHub Pages):** [`https://pcworm.github.io/gunes-dili/renkasha_visualizer/`](https://pcworm.github.io/gunes-dili/renkasha_visualizer/) *(real-time Web Audio `AnalyserNode` across the prime/Hilbert tracks)*

---

## Open-Science Bridges Across the WERR Ecosystem

* **Güneş Dili (53-Hölder Koma & Lean 4 Morphotactics):** [`pCwOrM/gunes-dili`](https://github.com/pCwOrM/gunes-dili) · Zenodo [`10.5281/zenodo.23273005`](https://doi.org/10.5281/zenodo.23273005)
* **WerrOzan (53-Koma Turkish Maqam & Microtonal Synthesis Studio):** [`pCwOrM/WerrOzan`](https://github.com/pCwOrM/WerrOzan)
* **Riemann Hypothesis Formal Replay Contributions (`Lean v4.36.0`):** [`pCwOrM/werr-lean-triage`](https://github.com/pCwOrM/werr-lean-triage) (`91` ported modules merged into `rohanarun/alpoge-rh-replay`)
* **WerreduR (Accessibility & Adaptive STEM Pedagogy):** [`jesmaat/WerreduR`](https://github.com/jesmaat/WerreduR)

*Open science advances humanity together.*
