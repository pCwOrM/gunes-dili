# Sub-Riemann `Theta(p) = (ln p)^2` × `Güneş Dili 53-TET` Sonification Experiment

Exploratory mathematical sonification and threshold-crossing experiment inspired by community input from **Elizabeth (`@Ellyrox110`)** on X ([original thread](https://x.com/Ellyrox110/status/2128606867077161398), [prime table](https://x.com/Ellyrox110/status/2128370558979154185)), with our live 14-second video demonstration posted at [x.com/pCwOrM/status/2128623389501751783](https://x.com/pCwOrM/status/2128623389501751783).

---

## 1. Mathematical Rule Tested
* **Log-Squared Prime Ladder:** $\Theta(p) = (\ln p)^2$ for primes $p$.
  * For $p \in \{2, 3, \dots, 41\}$, $\Theta(p) < 14.1347$ (below the first non-trivial Riemann zeta zero $\gamma_1 \approx 14.1347$).
  * At $p = 43$, $(\ln 43)^2 \approx 14.1466 > \gamma_1$.
* **Threshold-Triggered Harmonic Transition (`build_sub_riemann_demo.py`):**
  * **Pre-Jump (`0.0–7.0 s`):** $p_1 = 11$ ($\Theta_1 = 5.75$) + $p_2 = 13$ ($\Theta_2 = 6.58$) $\implies \Theta_1 + \Theta_2 = 12.33 < 14.1347$ $\to$ **53-TET Makam Hicaz** (`[0, 5, 17, 22, 31]`).
  * **Post-Jump (`7.0–14.0 s`):** $p_1 = 13$ ($\Theta_1 = 6.58$) + $p_2 = 17$ ($\Theta_2 = 8.03$) $\implies \Theta_1 + \Theta_2 = 14.61 \ge 14.1347$ $\to$ crosses $\gamma_1$ and resolves into **53-TET Makam Rast** (`[0, 9, 17, 22, 31, 40, 53]`) with `scipy.signal.hilbert` 90° stereo spatialization.

---

## 2. Three Grounded Exploratory Takeaways
*(Strictly exploratory signal-processing / sonification concepts — not verified dark-matter or fusion physics.)*

1. **53-TET Generative Sonification:** $\Theta(p) = (\ln p)^2$ provides a smooth, compressing log-squared phase ladder below $\gamma_1 \approx 14.1347$, and summing two sub-threshold prime modes across $\gamma_1$ acts as a natural harmonic tension-to-resolution trigger (e.g., Makam Hicaz $\to$ Makam Rast).
2. **Nonlinear Wave Mixing / Heterodyne Thresholding:** Two sub-threshold oscillatory components summing past a critical boundary to excite a single coherent regime parallels nonlinear heterodyne mixing and boundary-crossing dynamics in Orbital Error Dynamics (`OED v4.0`).
3. **Prime Log-Squared RF Channel Spacing (Toy Heuristic):** The table's frequency mapping $f(p) = \pi (\ln p)^2\text{ GHz}$ (`1.51–44.44 GHz`, spanning satellite `L` through `Ka` bands) is an inspiring toy heuristic for irrational/logarithmic filterbank spacing to reduce intermodulation overlap.

---

## 3. Files
* [`build_sub_riemann_demo.py`](build_sub_riemann_demo.py) — Audio & 720p30 video generator (`48 kHz` stereo WAV + `H.264` MP4)
* [`sub_riemann_53tet_demo.mp4`](sub_riemann_53tet_demo.mp4) — 14-second `720p30` video demo (`717 KB`)
* [`sub_riemann_53tet.wav`](sub_riemann_53tet.wav) — 48 kHz stereo master audio
