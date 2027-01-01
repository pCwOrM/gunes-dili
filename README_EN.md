<p align="center">
  <img src="assets/logo.png" alt="Sun Language (Gunes Dili) Logo" width="240"/>
</p>

# Sun Language (*Güneş Dili*) v2.0

### Deterministic Agglutinative Morphology, Machine-Checked Lean 4 Parse Uniqueness (`73` Theorems, `0 sorry`), 53-TET Harmonic Field $\mathbb{F}_{53}$, and `Sun-Lang`

[![CI](https://github.com/pCwOrM/gunes-dili/actions/workflows/ci.yml/badge.svg)](https://github.com/pCwOrM/gunes-dili/actions/workflows/ci.yml)
[![Lean 4 v4.21.0](https://img.shields.io/badge/Lean%204.21.0-73%20Theorems%20%7C%200%20sorry-blue.svg)](proofs/SunLanguage.lean)
[![Zenodo v2.0 DOI](https://img.shields.io/badge/Zenodo%20v2.0%20DOI-10.5281%2Fzenodo.25154049-blue.svg)](https://doi.org/10.5281/zenodo.25154049)
[![Zenodo Concept DOI](https://img.shields.io/badge/Zenodo%20Concept%20DOI-10.5281%2Fzenodo.23273005-purple.svg)](https://doi.org/10.5281/zenodo.23273005)
[![Live Web Portal](https://img.shields.io/badge/GitHub%20Pages-Live%20Portal-teal.svg)](https://pcworm.github.io/gunes-dili/)
[![Sun-Lang Studio](https://img.shields.io/badge/Sun--Lang%20Studio-Online%20IDE-gold.svg)](https://pcworm.github.io/gunes-dili/ide/)
[![License: BSL 1.1](https://img.shields.io/badge/License-BSL%201.1-red.svg)](LICENSE)

> **Language:** **English (`README_EN.md`)** | [Türkçe (`README.md`)](README.md)  
> **Terminology Standard (`WERR-STD-2026-REV4.2`):** In English computer science and formal-methods contexts we use **Sun Language** (short programming-language name: **Sun-Lang**). When referring to the 1935 historical linguistic framework we use the hyphenated scholarly form **Sun-Language Theory** (*Güneş-Dil Teorisi*).

---

## 1. Overview & Scientific Positioning

**Sun Language** is a constructive, zero-ambiguity formal language and deterministic morphological engine built in Python, JavaScript, and **Lean 4 (`v4.21.0`)**.

- **Historical Context & Epistemological Scope:** Mainstream comparative linguistics (Heyd 1954; Lewis 1999; Laut 2000; Aytürk 2004, 2009; Sinitsyn 2026) treats the 1935–1938 *Sun-Language Theory* monogenesis (*Ursprache*) hypothesis as historically abandoned. **Sun Language v2.0 makes zero historical monogenesis or anthropological claims.** Instead, it abstracts the 1935 radial root-emission motif (`Ag` center + concentric suffix rings) strictly as a **deterministic finite-state automaton (Chomsky Type-3 DFA)** eliminating allomorphy and morphological ambiguity via the invariant `1 suffix = 1 surface form = 1 grammatical function`.
- **Machine-Checked Zero-Ambiguity Proofs (`73` Theorems, `0 sorry`, `0 custom axioms`):** Rather than asserting determinism informally, `proofs/SunLanguage/` formally constructs both the encoder (`encodeWord`) and deterministic boundary splitter (`decodeWord`) in zero-dependency Lean `4.21.0` and proves exact round-trip inversion (`decode_encode_roundtrip`) and global injectivity (`encodeWord_injective`).
- **53-TET Finite Field $\mathbb{F}_{53}$ & Microtonal Audio:** Maps the 53 canonical suffixes onto the 53-Holder Comma octave circle (`f0 * 2^(k/53)`), formally proving primality of 53, generator surjectivity for both the pure fifth (`31/53`, error `< 0.1` cent) and the Golden Ratio lock (`37/53`, error `~4.5` cents), and classical Turkish Makam scale invariants (`Rast`, `Hicaz`, `Huseyni`, `Huzzam`).
- **Constant-Storage ($O(1)$ / 24-Byte) Procedural Coupling:** Each suffix is embedded on the Complex Quadratic Boundary ($\partial \mathcal{M}$) using exactly 3 float64 coordinates (`24` bytes per morpheme, `1,272` bytes total for all 53 suffixes) and bridged directly to the WERR Lean 4 ecosystem (`WerrScienceBridge` & `lean-tr-law`).

---

## 2. 30-Second Quick Start (Lean 4 + Python)

```bash
git clone https://github.com/pCwOrM/gunes-dili.git && cd gunes-dili

# 1. Verify all 73 Lean 4.21.0 theorems + strict #print axioms audit (0 sorry, 0 custom axioms)
python scripts/audit_lean_axioms.py

# 2. Run all 27 Python morphology, 53-TET, and Sun-Lang compiler tests
pytest -v

# 3. Run a Sun-Lang (.gns) program
python -m gunes_lang gunes_lang/examples/04_werr_rezonans.gns
```

---

## 3. Machine-Checked Lean 4 Proof Suite (`proofs/SunLanguage/`)

All 4 modules compile with zero external dependencies under `leanprover/lean4:v4.21.0` and are verified on every push by GitHub Actions CI (`scripts/audit_lean_axioms.py`):

| Module | Theorems | Core Verified Results (`0 sorry`, `0 custom axioms`) |
| :--- | :---: | :--- |
| [`SunLanguage/Morphology.lean`](proofs/SunLanguage/Morphology.lean) | **23** | `suffixed_word_exact_one_cc` (exact-1 `CC` junction for all `n >= 1`), `decode_encode_roundtrip` (constructive zero-ambiguity inverse), `encodeWord_injective`, `dfa_run_deterministic`, `dfa_run_slot_monotone`, `dfa_rejects_same_slot` |
| [`SunLanguage/Holder53Field.lean`](proofs/SunLanguage/Holder53Field.lean) | **25** | Primality of 53, modular inverses in $\mathbb{F}_{53}$ (`31*12 = 1`, `37*43 = 1`, `17*25 = 1`), `fifth_generates_all_53`, `phi_generates_all_53`, exact integer bounds `2^84 < 3^53` & `1000*3^53 < 1003*2^84`, Golden Ratio `37/53` bracket, 4 Makam scale invariants |
| [`SunLanguage/SunLangSemantics.lean`](proofs/SunLanguage/SunLangSemantics.lean) | **11** | Big-step expression & fuel-bounded operational semantics for `Sun-Lang`, `evalExpr_deterministic`, `evalExpr_mod53_range`, `execStmt_deterministic`, `ag_wer_fifth_fourth_octave`, `execStmt_total` |
| [`SunLanguage/EcosystemBridge.lean`](proofs/SunLanguage/EcosystemBridge.lean) | **14** | Complex Quadratic Boundary Dynamics ($\partial \mathcal{M}$) Gaussian norm & parity invariants, $\mathbb{Z}/9\mathbb{Z}$ ideal $\mathcal{I}_3$ closure, CRT coprimality $\gcd(53,9)=1$, Constant-Storage `24`-byte footprint (`53 * 24 = 1,272` bytes), and `legal_morph_token_unambiguous` bridging directly to [`pCwOrM/lean-tr-law`](https://github.com/pCwOrM/lean-tr-law) |
| **Total (`SunLanguage` Suite)** | **73** | **Verified via `#print axioms`: `['Classical.choice', 'Quot.sound', 'propext']` only** |

---

## 4. Live Interactive Portals & Academic Literature Library

| Portal / Resource | Description | Link |
| :--- | :--- | :--- |
| **Main Interactive Web Portal** | Live Turkish -> Sun Language analyzer, 53-Holder Comma wheel, Web Audio synth, and verified Lean 4 showcase | [`pcworm.github.io/gunes-dili/`](https://pcworm.github.io/gunes-dili/) |
| **Sun-Language Theory Literature Library** | Interactive scholarly archive (24 verified references: 1935–2026) with category filters and 1-click BibTeX copy | [`pcworm.github.io/gunes-dili/library/`](https://pcworm.github.io/gunes-dili/library/) · [Markdown](docs/SUN_LANGUAGE_THEORY_LITERATURE_LIBRARY.md) |
| **Sun-Lang Online Studio (IDE)** | In-browser compiler, syntax highlighter, and telemetry runner for `.gns` programs | [`pcworm.github.io/gunes-dili/ide/`](https://pcworm.github.io/gunes-dili/ide/) |
| **Constant-Storage (24-Byte) Morphology Lab** | Offline-capable browser DFA laboratory + UD Turkish benchmark audit | [`pcworm.github.io/gunes-dili/lab/`](https://pcworm.github.io/gunes-dili/lab/) |
| **53-TET Riemann & Sovereignitia Visualizer** | Community 48 kHz True Hilbert Stereo 53-TET showcase (`@Renkasha` x `@pCwOrM`, 7 tracks + 4 MP4 videos) | [`pcworm.github.io/gunes-dili/renkasha_visualizer/`](https://pcworm.github.io/gunes-dili/renkasha_visualizer/) · [Archive](community/renkasha_prime_sonification/README.md) |
| **Solar-ENSO 3D WebGL Mirror Observatory** | Real NASA SDO AIA 193A + NOAA CRW SST spherical harmonic test & 4-act 53-TET Makam audio (`@Voltardark`) | [`pcworm.github.io/gunes-dili/solar_enso_mirror/`](https://pcworm.github.io/gunes-dili/solar_enso_mirror/) · [Archive](community/voltardark_solar_enso_mirror/README.md) |

---

## 5. Preprint v2.0 & Reproducibility Artifacts (`zenodo_package/`)

- **Live Zenodo v2.0.0 Record:** [`10.5281/zenodo.25154049`](https://doi.org/10.5281/zenodo.25154049) (Concept DOI: [`10.5281/zenodo.23273005`](https://doi.org/10.5281/zenodo.23273005))
- **Camera-Ready Preprint (v2.0, 6 pages, 4 × 300-DPI figures, 24 CrossRef-audited citations):** [`zenodo_package/Sun_Language_v2_WERR_Preprint.pdf`](zenodo_package/Sun_Language_v2_WERR_Preprint.pdf) · [LaTeX Source](zenodo_package/Sun_Language_v2_WERR_Preprint.tex) · [BibTeX](zenodo_package/references.bib)
- **Empirical Highlights (`proofs/kanit_defteri.json`):** `2,048` states × `53` suffixes (`0` DFA violations); `1,291,220` suffix strings -> `84,124` valid words (`0` parse errors); UD Turkish BOUN+IMST (`17,297` tokens) -> `99.28%` valid generation, `100.0%` round-trip parse recovery, `94.53%` root recovery; allomorphy `5.72 -> 1.00` forms/function and parse ambiguity `2.66 -> 1.00` at a `+9.0%` length trade-off (`6.45 -> 7.03` chars).
- **WERR Lean 4 Ecosystem Bridge:** `73` zero-sorry theorems in `SunLanguage` integrated into the live WERR corpus (**`17` original suites · `105` files · `1,642` original theorems + `1,653` external axiom-free reference theorems = `3,295` searchable `0 sorry` theorems** across `6` formal bridges and `11` disciplines).
- **Release Bundles & Checksums:** [`zenodo_bundle_sun_language_v2.0.zip`](zenodo_package/zenodo_bundle_sun_language_v2.0.zip) · [`arxiv_sun_language_v2_source.tar.gz`](zenodo_package/arxiv_sun_language_v2_source.tar.gz) · [`SHA256SUMS.txt`](zenodo_package/SHA256SUMS.txt) · [`ZENODO_V2_UPLOAD_GUIDE.md`](zenodo_package/ZENODO_V2_UPLOAD_GUIDE.md)

---

## 6. Limitations, Scope & Reproducibility

- **Synthetic Formal Grammar vs. Natural Language:** Zero morphological ambiguity (`decode_encode_roundtrip`) holds strictly for the canonical **Sun Language** synthetic grammar (`CV` suffixes, consonant-final roots with zero internal `CC`). Natural Turkish input processed by `tokenizer/gunes_dil_v4.py` uses lexical disambiguation over TDK + Universal Dependencies corpora.
- **No Historical Monogenesis Claims:** All references to the 1935 *Sun-Language Theory* are strictly historical and architectural motifs, grounded in peer-reviewed historiography (`Heyd 1954`, `Lewis 1999`, `Laut 2000`, `Aytürk 2004/2009`, `Sinitsyn 2026`).
- **Open Science & Patent Priority:** Released under **BSL 1.1** (free for all academic, educational, and non-commercial research; converts to Apache 2.0 on `2030-01-01`). Related procedural neural synthesis and connectome methods are covered by Turkish Patent Applications `TR 2026/016285` and `TR 2026/016633`.

---

## 7. Authors & Affiliations (Tier-4 Web & Repository Standard)

- **Volkan Dagli** (`@pCwOrM`, ORCID: `0009-0000-1587-8703`, `dblp: 117/8590`) | Middle East Technical University & ITouch Systems (Cukurova University Technopark)
- **Bekirhan Dagli** (`@bdagli_web`, ORCID: `0009-0002-8316-6593`) | ITouch Systems (Cukurova University Technopark)
- **Daghan Dagli** (`@lexovian`, ORCID: `0009-0003-2492-8313`) | Toros University
- **Semih Salar** | ITouch Systems (Cukurova University Technopark)
- **Zerrin Dagli** (`@jesmaat`, ORCID: `0000-0001-9490-6425`) | Toros University

*Contact:* `ask@answerr.me` · *Master Ecosystem:* [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) · [`pCwOrM/lean-tr-law`](https://github.com/pCwOrM/lean-tr-law)
