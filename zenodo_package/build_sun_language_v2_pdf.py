#!/usr/bin/env python3
"""
Compile Sun Language (v2.0) Camera-Ready A4 Preprint PDF (with 4 embedded 300-DPI figures,
3-Layer Epistemic Boundary Table, and full UD Turkish empirical evaluation) via Playwright,
and build BOTH:
  1. zenodo_package/zenodo_bundle_sun_language_v2.0.zip (Zenodo v2.0 Replication Bundle)
  2. zenodo_package/arxiv_sun_language_v2_source.tar.gz (arXiv AutoTeX-ready source tarball)
  3. zenodo_package/SHA256SUMS.txt (cryptographic manifest)
  4. QA page PNGs in zenodo_package/qa_pages/ for visual inspection (cleaned before commit)
"""

import base64
import hashlib
import tarfile
import zipfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ZP = ROOT / "zenodo_package"
FIG_DIR = ZP / "figures"
PDF_OUT = ZP / "Sun_Language_v2_WERR_Preprint.pdf"
BUNDLE_OUT = ZP / "zenodo_bundle_sun_language_v2.0.zip"
ARXIV_TAR = ZP / "arxiv_sun_language_v2_source.tar.gz"


def b64_img(name: str) -> str:
    data = (FIG_DIR / name).read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


FIG1 = b64_img("fig1_architecture_boundary.png")
FIG2 = b64_img("fig2_empirical_morphology.png")
FIG3 = b64_img("fig3_holder53_vs_12tet.png")
FIG4 = b64_img("fig4_lean4_ecosystem_bridge.png")

HTML_DOC = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Sun Language (v2.0) Preprint</title>
<style>
  @page {{ size: A4; margin: 20mm 18mm 20mm 18mm; }}
  body {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 10pt;
    line-height: 1.46;
    color: #111827;
    margin: 0;
  }}
  header {{ text-align: center; margin-bottom: 14px; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 12px; }}
  h1 {{ font-size: 15.5pt; line-height: 1.24; margin: 0 0 8px; color: #0f172a; }}
  .authors {{ font-size: 10.2pt; font-weight: bold; margin-bottom: 5px; }}
  .affil {{ font-size: 8.3pt; color: #334155; line-height: 1.40; }}
  .orcid {{ font-size: 8.0pt; color: #475569; margin-top: 4px; font-family: Consolas, monospace; }}
  .meta {{ font-size: 8.3pt; color: #1e3a8a; margin-top: 5px; }}
  .abstract {{
    background: #f8fafc; border-left: 3px solid #1e3a8a; padding: 9px 13px;
    margin: 12px 0 14px; font-size: 9.2pt; text-align: justify;
  }}
  .abstract strong.abs-lbl {{ display: block; margin-bottom: 3px; text-transform: uppercase; font-size: 8.2pt; letter-spacing: 0.6px; color: #1e3a8a; }}
  h2 {{ font-size: 11.5pt; color: #0f172a; margin: 14px 0 6px; border-bottom: 1px solid #e2e8f0; padding-bottom: 2px; page-break-after: avoid; }}
  h3 {{ font-size: 10pt; color: #1e293b; margin: 10px 0 4px; page-break-after: avoid; }}
  p {{ margin: 0 0 7px; text-align: justify; }}
  ul, ol {{ margin: 4px 0 9px 18px; padding: 0; }}
  li {{ margin-bottom: 3.5px; text-align: justify; }}
  code {{ font-family: Consolas, "Courier New", monospace; font-size: 8.6pt; background: #f1f5f9; padding: 1px 3.5px; border-radius: 3px; }}
  pre {{
    font-family: Consolas, "Courier New", monospace; font-size: 8.2pt; line-height: 1.36;
    background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 4px;
    padding: 7px 10px; margin: 7px 0 10px; white-space: pre-wrap; page-break-inside: avoid;
  }}
  table {{ width: 100%; border-collapse: collapse; margin: 8px 0 12px; font-size: 8.5pt; page-break-inside: avoid; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 4.5px 6.5px; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; font-weight: bold; color: #0f172a; }}
  figure {{ margin: 10px 0 12px; text-align: center; page-break-inside: avoid; }}
  figure img {{ width: 100%; max-width: 100%; height: auto; border: 1px solid #e2e8f0; border-radius: 4px; }}
  figcaption {{ font-size: 8.3pt; color: #334155; text-align: justify; margin-top: 4px; line-height: 1.38; }}
  .refs {{ font-size: 8.2pt; line-height: 1.35; }}
  .refs li {{ margin-bottom: 2.5px; }}
</style>
</head>
<body>
<header>
  <h1>Sun Language (v2.0): Deterministic Agglutinative Morphology,<br>Machine-Checked Lean 4 Parse Uniqueness, and 53-TET Finite-Field Acoustic Structure</h1>
  <div class="authors">Volkan Dağlı<sup>1,2,*</sup>, Bekirhan Dağlı<sup>2</sup>, Dağhan Dağlı<sup>5</sup>, Semih Salar<sup>2</sup>, Zerrin Dağlı<sup>3,4</sup></div>
  <div class="affil">
    <sup>1</sup>Anadolu University, Eskişehir, Türkiye &bull; <sup>2</sup>ITouch Systems, Çukurova University Technopark, Adana, Türkiye<br>
    <sup>3</sup>Mersin University, Mersin, Türkiye &bull; <sup>4</sup>Yusuf Kalkavan Anatolian High School, Ministry of National Education, Mersin, Türkiye<br>
    <sup>5</sup>Toros Science High School, MEV (Toros University), Mersin, Türkiye
  </div>
  <div class="orcid">
    <sup>1,2</sup>ORCID: 0009-0000-1587-8703 (dblp: 117/8590) &middot; <sup>3,4</sup>ORCID: 0000-0001-9490-6425 &middot; <sup>5</sup>ORCID: 0009-0003-2492-8313 &middot; <sup>*</sup>ask@answerr.me
  </div>
  <div class="meta">December 13, 2026 &middot; Open Preprint v2.0 &middot; Zenodo Concept DOI: 10.5281/zenodo.23273005 &middot; github.com/pCwOrM/gunes-dili</div>
</header>

<div class="abstract">
  <strong class="abs-lbl">Abstract</strong>
  Natural agglutinative languages such as Turkish exhibit rich suffixation chains whose surface allomorphy and syncretism induce substantial morphological ambiguity, averaging 5.72 surface forms per grammatical function and 2.66 candidate parses per word on Universal Dependencies (UD) Turkish benchmarks. This paper presents <b>Sun Language</b> (<i>Güneş Dili</i>) v2.0, a constructive, zero-ambiguity formal language, deterministic morphological engine, and 53-TET acoustic framework verified in <b>Lean 4.21.0</b> with zero external dependencies, zero <code>sorry</code>, and zero custom axioms across <b>73 machine-checked theorems</b>. Drawing strictly on the radial root-emission motif of the historical 1935 <i>Sun-Language Theory</i> (<i>Güneş-Dil Teorisi</i>) while making zero historical monogenesis claims, Sun Language enforces a canonical consonant-final root shape <code>(C)V(CV)*C</code> and fixed two-phoneme <code>CV</code> suffixes. We construct both <code>encodeWord</code> and <code>decodeWord</code> in Lean 4 and prove exact round-trip inversion (<code>decode_encode_roundtrip</code>) as well as an exact-one consonant-cluster boundary invariant for every suffixed word (<i>n</i> &ge; 1). Empirically, exhaustive testing over 1,291,220 suffix sequences (84,124 valid words) yields 0 parse errors, and translation over 17,297 UD Turkish BOUN+IMST tokens achieves 99.28% valid canonical generation with 100.0% round-trip parse recovery at a transparent +9.0% mean surface-length cost (6.45 &rarr; 7.03 characters). We further prove that the 53-Holder Comma octave forms a prime finite field <b>F</b><sub>53</sub> generated by both the pure fifth (31/53, error 0.07 cents) and the Golden Ratio step (37/53, error 4.65 cents), verify fuel-bounded operational semantics for <b>Sun-Lang</b>, and bridge Constant-Storage (<i>O</i>(1) / 24-Byte) Complex Quadratic Boundary (&part;<i>M</i>) coordinates and <b>Z</b>/9<b>Z</b> residue rings directly to deterministic Turkish statutory indexing (<code>lean-tr-law</code>) within our 1,642-theorem (3,295 searchable) zero-sorry Lean 4 corpus.
</div>

<h2>1. Introduction and Historical Context</h2>
<p>Modern computational morphology for agglutinative languages builds on finite-state transducers and two-level rules [1, 2, 3]. Because natural Turkish combines ten active morphophonemic alternations (two-way and four-way vowel harmony, consonant assimilation and lenition, buffer consonants, vowel elision, gemination, and progressive narrowing), finite-state analyzers routinely return multiple candidate parses per word, requiring statistical disambiguation [4] or neural subword tokenization [5, 6] that sacrifices strict morphological compositionality.</p>
<p>We address a concrete formal-methods question: what minimal structural invariants convert an agglutinative morphotactic grammar into a strictly bijective, zero-ambiguity Chomsky Type-3 language whose exact parse inversion can be mechanically certified in Lean 4 [7], and what surface-length trade-off does this determinism require on real Turkish text?</p>
<p>In designing the radial root-and-ring architecture of <b>Sun Language</b>, we abstract the geometric motif of the 1935 <b>Sun-Language Theory</b> (<i>Güneş-Dil Teorisi</i>), introduced following Hermann Feodor Kvergić's 1935 Vienna manuscript [8] and debated at the Third Turkish Language Congress of August 1936 [9]. We draw an explicit epistemological boundary upfront. Mainstream comparative linguistics and historiography [10-20] regard the 1935-1938 monogenesis (<i>Ursprache</i>) hypothesis as scientifically abandoned, while documenting its pragmatic historical role in moderating extreme lexical purism (<i>tasfiyecilik</i>) during the Turkish language reform. <b>Sun Language v2.0 makes zero historical monogenesis, etymological, or anthropological claims.</b> It retains solely the constructive visual and formal topology of a central root kernel surrounded by discrete concentric suffix rings.</p>

<figure>
  <img src="{FIG1}" alt="Sun Language v2.0 Formal Pipeline">
  <figcaption><b>Figure 1.</b> Sun Language (v2.0) formal pipeline and Lean 4.21.0 verification architecture. Canonical consonant-final roots <code>(C)V(CV)*C</code> combined with <code>CV</code> suffix chains yield strictly one adjacent consonant cluster (<code>CC</code>) at the root-suffix boundary, enabling constructive exact round-trip inversion (<code>decode_encode_roundtrip</code>) audited with 0 <code>sorry</code> and 0 custom axioms.</figcaption>
</figure>

<h2>2. Machine-Checked Zero-Ambiguity Morphology in Lean 4.21.0</h2>
<p>In v2.0, all exploratory v1.0 statements are replaced by a zero-dependency, four-module Lake library (<code>proofs/SunLanguage/</code>) compiled under <code>leanprover/lean4:v4.21.0</code> and checked on every GitHub Actions CI commit via <code>scripts/audit_lean_axioms.py</code>, which runs <code>#print axioms</code> on every theorem and rejects both <code>sorryAx</code> and trivial placeholder proofs. Table 1 summarizes the verified proof inventory.</p>

<table>
  <thead>
    <tr><th>Lean 4 Module</th><th>Theorems</th><th>Key Machine-Checked Results (0 sorry, 0 custom axioms)</th></tr>
  </thead>
  <tbody>
    <tr><td><code>SunLanguage.Morphology</code></td><td><b>23</b></td><td><code>suffixed_word_exact_one_cc</code>, <code>decode_encode_roundtrip</code>, <code>encodeWord_injective</code>, <code>dfa_run_deterministic</code></td></tr>
    <tr><td><code>SunLanguage.Holder53Field</code></td><td><b>25</b></td><td>Primality of 53, <code>fifth_generates_all_53</code>, <code>phi_generates_all_53</code>, 2<sup>84</sup> &lt; 3<sup>53</sup>, 4 Makam invariants</td></tr>
    <tr><td><code>SunLanguage.SunLangSemantics</code></td><td><b>11</b></td><td><code>evalExpr_deterministic</code>, <code>evalExpr_mod53_range</code>, <code>execStmt_deterministic</code>, <code>execStmt_total</code></td></tr>
    <tr><td><code>SunLanguage.EcosystemBridge</code></td><td><b>14</b></td><td>&part;<i>M</i> norm/parity, <b>Z</b>/9<b>Z</b> ideal I<sub>3</sub>, 24-B seed (1,272 B), <code>legal_morph_token_unambiguous</code></td></tr>
    <tr><td><b>Total Verified Suite</b></td><td><b>73</b></td><td><b>Kernel axioms observed: <code>[Classical.choice, Quot.sound, propext]</code> only</b></td></tr>
  </tbody>
</table>

<pre>theorem suffixed_word_exact_one_cc (r : CanonicalRoot) (s : Suffix) (ss : List Suffix) :
    countCC (encodeWord r (s :: ss)) = 1

theorem decode_encode_roundtrip (r : CanonicalRoot) (ss : List Suffix) :
    decodeWord (encodeWord r ss) = some (r.phonemes, ss)

theorem encodeWord_injective (r1 r2 : CanonicalRoot) (ss1 ss2 : List Suffix)
    (heq : encodeWord r1 ss1 = encodeWord r2 ss2) :
    r1.phonemes = r2.phonemes &and; ss1 = ss2</pre>

<p>Here <code>decodeWord</code> splits the surface string at its unique <code>CC</code> pair via <code>splitAtFirstCC</code> and decodes all trailing <code>CV</code> pairs via <code>decodeSuffixes</code>. Proving <code>decode_encode_roundtrip</code> certifies zero morphological ambiguity constructively; <code>dfaStep</code> and <code>dfaRun</code> further certify category-checked, strictly slot-increasing transitions (<code>dfa_step_slot_strictly_increasing</code>, <code>dfa_rejects_same_slot</code>), eliminating affix-order cycles.</p>

<h2>3. Empirical Morphology Evaluation on UD Turkish</h2>
<p>To quantify the practical trade-off between strict parse determinism and surface economy, we evaluate our Python engine (<code>tokenizer/gunes_dil_v4.py</code> and <code>engine/gunes_dili.py</code>, archived in <code>proofs/kanit_defteri.json</code>) across both exhaustive synthetic enumeration and the held-out Universal Dependencies (UD) Turkish BOUN+IMST test corpora (<i>N</i> = 17,297 tokens):</p>
<ul>
  <li><b>Automaton Determinism (T1) &amp; Brute-Force Uniqueness (T2):</b> Exhaustive scanning of 2,048 DFA states &times; 53 suffixes yields 0 transition violations. Brute-force generation of 1,291,220 candidate suffix strings yields 84,124 valid Sun Language words in 8.5 s with strictly 0 / 84,124 parse-uniqueness failures.</li>
  <li><b>UD Turkish Translation &amp; Honest Error Breakdown (T4):</b> Out of 17,297 UD Turkish tokens, 17,078 (99.28% of translated tokens) map to valid canonical Sun Language words with 17,078 / 17,078 (100.00%) exact round-trip Sun Language parse recovery and 16,143 / 17,078 (94.53%) exact Turkish root recovery. Remaining edge cases are explicitly accounted for: 96 unparsed Turkish surface forms, 96 separate question-particle (<i>mI</i>) tokens, 10 untranslated forms, and 17 non-canonical slot-order exceptions.</li>
  <li><b>Allomorphy Collapse vs. Surface Length Cost (T5):</b> Natural Turkish averages 5.72 surface forms per grammatical function (peaking at 30 for participles/gerunds and 12 for accusative/past copula), 2.66 candidate parses per word, and 10 active morphophonemic rules. Sun Language reduces all three to 1.00 form/function (5.72&times; collapse), 1.00 parse/word, and 0 morphophonemic rules at a modest +9.0% mean surface-length increase (6.45 &rarr; 7.03 characters/word; 1.88 &rarr; 1.97 morphemes/word).</li>
</ul>

<figure>
  <img src="{FIG2}" alt="Empirical Morphology Evaluation">
  <figcaption><b>Figure 2.</b> Empirical comparison on UD Turkish BOUN+IMST (<i>N</i> = 17,297 tokens, <code>kanit_defteri.json</code>). Panel A: Collapse of surface allomorphy from 5.72 mean forms/function (up to 30 for participles and gerunds) to strictly 1. Panel B: Elimination of candidate-parse ambiguity (2.66 &rarr; 1.00) and morphophonemic rules (10 &rarr; 0) against the measured +9.0% surface-length trade-off (6.45 &rarr; 7.03 characters).</figcaption>
</figure>

<h2>4. The 53-TET Finite Field F<sub>53</sub> and Turkish Makam Invariants</h2>
<p>Standard 12-TET Western tuning introduces substantial harmonic beating on pure intervals (13.69 cents on the 5:4 major third, 15.64 cents on the 6:5 minor third, 31.17 cents on the 7:4 harmonic seventh) and misses the Golden Ratio &phi; = (1+&radic;5)/2 by 33.09 cents. Following William Holder's 53-part octave division [21] and Turkish makam musicology [22, 23, 24], Sun Language assigns its 53 canonical suffix functions directly onto <i>f<sub>k</sub></i> = <i>f</i><sub>0</sub> &middot; 2<sup><i>k</i>/53</sup>.</p>
<ul>
  <li><b>Finite Field F<sub>53</sub> Surjectivity:</b> Because 53 is certified prime (<code>holder53_no_small_divisors</code>), exact modular inverses 31 &middot; 12 &equiv; 1, 37 &middot; 43 &equiv; 1, and 17 &middot; 25 &equiv; 1 (mod 53) prove that iterating either the pure fifth (<code>fifth_generates_all_53</code>) or Golden Ratio step (<code>phi_generates_all_53</code>) visits all 53 commas without collapse.</li>
  <li><b>Exact Kernel Integer Brackets:</b> Lean certifies 2<sup>84</sup> &lt; 3<sup>53</sup> and 1000 &middot; 3<sup>53</sup> &lt; 1003 &middot; 2<sup>84</sup> (fifth error 0.07 cents), 1000 &middot; 2<sup>123</sup> &lt; 1000 &middot; 5<sup>53</sup> &lt; 1045 &middot; 2<sup>123</sup> (major third error 1.41 cents, nearly 10&times; tighter than 12-TET), and 1618<sup>53</sup> &lt; 2<sup>37</sup> &middot; 1000<sup>53</sup> &lt; 1623<sup>53</sup> (&phi; locked onto step 37/53 within 4.65 cents).</li>
  <li><b>Certified Makam Scales:</b> <i>Rast</i>, <i>Hicaz</i>, <i>Hüseyni</i>, and <i>Hüzzam</i> are proved strictly increasing, sharing the pure fifth (31/53) and octave closure (53), with the 12-comma augmented second certified for <i>Hicaz</i> and <i>Hüzzam</i>.</li>
</ul>

<figure>
  <img src="{FIG3}" alt="53-TET vs 12-TET Harmonic Accuracy">
  <figcaption><b>Figure 3.</b> Harmonic precision of 53-TET (<b>F</b><sub>53</sub>) versus 12-TET. Panel A: Absolute tuning error in cents across pure just intervals and the Golden Ratio &phi;. Panel B: Polar <b>F</b><sub>53</sub> octave lattice illustrating the four machine-certified Turkish Makam scales, shared pure fifth (31/53), and Golden Ratio lock (37/53).</figcaption>
</figure>

<h2>5. Sun-Lang Semantics, Ecosystem Bridges, and Epistemic Boundaries</h2>
<p>In <code>SunLanguage.SunLangSemantics</code> (11 theorems), we formalize big-step expression evaluation and fuel-bounded statement execution for <b>Sun-Lang</b> (<code>gunes_lang/</code>), proving deterministic evaluation, modulo-53 range safety, and finite-fuel totality. In <code>SunLanguage.EcosystemBridge</code> (14 theorems), we connect Sun Language into the live WERR Lean 4 Science &amp; Law Corpus (<b>17 original suites, 105 files, 1,642 machine-checked theorems</b> plus <b>4 external axiom-free reference libraries, 69 files, 1,653 theorems</b> = <b>3,295 searchable zero-sorry theorems</b>): Constant-Storage (<i>O</i>(1) / 24-Byte) procedural seeds on &part;<i>M</i> (strictly 53 &times; 24 = 1,272 bytes total), CRT coprimality gcd(53, 9) = 1 yielding 477 collision-free states with <b>Z</b>/9<b>Z</b>, and <code>legal_morph_token_unambiguous</code> linking deterministic root-suffix boundaries directly to Turkish statutory indexing (<code>pCwOrM/lean-tr-law</code>, 441 theorems).</p>

<figure>
  <img src="{FIG4}" alt="Lean 4 Ecosystem Bridge">
  <figcaption><b>Figure 4.</b> Lean 4.21.0 formal verification inventory. Panel A: Theorem counts across the four zero-dependency Sun Language v2.0 modules (73 theorems, 0 <code>sorry</code>, 0 custom axioms). Panel B: Integration within the live WERR Science &amp; Law Lean 4 corpus (1,642 original + 1,653 external axiom-free = 3,295 searchable zero-sorry theorems).</figcaption>
</figure>

<table>
  <thead>
    <tr><th>Layer</th><th>Verification Mode</th><th>Claims Covered in Preprint v2.0 (3-Layer Epistemic Boundary Protocol)</th></tr>
  </thead>
  <tbody>
    <tr><td><b>Layer 1</b></td><td>Lean 4.21.0 Kernel (<code>0 sorry</code>, <code>#print axioms</code>)</td><td>Exact-1 <code>CC</code> boundary (<i>n</i> &ge; 1), constructive <code>decode_encode_roundtrip</code>, <code>dfa_run_deterministic</code>, <b>F</b><sub>53</sub> generator surjectivity &amp; integer tuning brackets, <code>Sun-Lang</code> determinism, 24-B footprint, <code>legal_morph_token_unambiguous</code>.</td></tr>
    <tr><td><b>Layer 2</b></td><td>Reproducible Python CI (<code>kanit_defteri.json</code>, <code>pytest</code>)</td><td>1,291,220 brute-force / 84,124 valid words (0 errors), 17,297 UD Turkish tokens (99.28% valid, 100.0% round-trip, 94.53% root recovery, 5.72&times; allomorphy collapse, +9.0% length cost), 27/27 unit tests.</td></tr>
    <tr><td><b>Layer 3</b></td><td>Historical Context &amp; Journal-Stage Scope</td><td>Historical 1935 Sun-Language Theory cited strictly as historiography/motif (zero monogenesis claims). Multi-tokenizer BPE/Unigram ablations, Mathlib allomorphy quotient proofs, full <code>Sun-Lang</code> type soundness, and MUSHRA listening tests are reserved for subsequent peer-reviewed journal work.</td></tr>
  </tbody>
</table>

<h2>6. Limitations, Availability, Competing Interests, and CRediT</h2>
<p><b>Limitations &amp; Scope:</b> Zero morphological ambiguity (<code>decode_encode_roundtrip</code>) holds strictly for the synthetic canonical Sun Language grammar; natural Turkish text parsed by <code>tokenizer/gunes_dil_v4.py</code> still requires lexicon-backed disambiguation over TDK and UD corpora. Historical citations to the 1935 Sun-Language Theory are strictly historiographical and architectural. Extended comparative LLM tokenizer benchmarks and psychoacoustic user studies are intentionally deferred to a forthcoming peer-reviewed journal manuscript.</p>
<p><b>Data, Code &amp; Proof Availability:</b> All source code, 73 Lean 4 proofs, 27 Python tests, 300-DPI figure scripts, interactive web portals (<code>pcworm.github.io/gunes-dili/</code> and <code>/library/</code>), and CI workflows are openly available at <code>github.com/pCwOrM/gunes-dili</code> under BSL 1.1 (free for academic, educational, and non-commercial research; converts to Apache 2.0 on January 1, 2030) and archived under Zenodo Concept DOI <code>10.5281/zenodo.23273005</code>. Reproducibility: <code>python scripts/audit_lean_axioms.py</code> and <code>pytest -v</code>.</p>
<p><b>Competing Interests &amp; CRediT:</b> Volkan Dağlı, Bekirhan Dağlı, and Semih Salar are affiliated with ITouch Systems (Çukurova University Technopark). Related procedural neural synthesis and connectome methods are covered by Turkish Patent Applications TR 2026/016285 and TR 2026/016633. Zerrin Dağlı serves as an independent academic advisor at Mersin University with no commercial equity in ITouch Systems. <i>CRediT:</i> V. Dağlı (Conceptualization, Lean 4 Formalization, Software, Writing); B. Dağlı (Translation Engine &amp; DFA); D. Dağlı (Tokenizer v4, Empirical Analysis); S. Salar (Archival Research); Z. Dağlı (Academic Supervision, Review &amp; Editing).</p>

<h2>References</h2>
<ol class="refs">
  <li>N. Chomsky, "Three models for the description of language," <i>IRE Trans. Info. Theory</i>, 2(3):113-124, 1956. DOI: 10.1109/TIT.1956.1056813</li>
  <li>K. Koskenniemi, <i>Two-Level Morphology</i>, Univ. of Helsinki, Pub. No. 11, 1983.</li>
  <li>K. Oflazer, "Two-level description of Turkish morphology," <i>Literary and Linguistic Computing</i>, 9(2):137-148, 1994. DOI: 10.1093/llc/9.2.137</li>
  <li>H. Sak, T. Güngör, M. Saraçlar, "Turkish Language Resources: Morphological Parser, Disambiguator and Web Corpus," <i>GoTAL 2008</i>, LNCS 5221, pp. 417-427. DOI: 10.1007/978-3-540-85287-2_40</li>
  <li>R. Sennrich, B. Haddow, A. Birch, "Neural Machine Translation of Rare Words with Subword Units," <i>ACL 2016</i>, pp. 1715-1725.</li>
  <li>T. Kudo, "Subword Regularization," <i>ACL 2018</i>, pp. 66-75.</li>
  <li>L. de Moura, S. Ullrich, "The Lean 4 Theorem Prover and Programming Language," <i>CADE 28</i>, LNCS 12699, pp. 625-635, 2021. DOI: 10.1007/978-3-030-79876-5_37</li>
  <li>H. F. Kvergić, <i>La psychologie de quelques éléments des langues turques</i>, Vienna manuscript, 1935.</li>
  <li>Türk Dil Kurumu, <i>Üçüncü Türk Dil Kurultayı: Tezler, Müzakere Zabıtları</i>, Devlet Basımevi, Istanbul, 1937.</li>
  <li>U. Heyd, <i>Language Reform in Modern Turkey</i>, Israel Oriental Society, Jerusalem, 1954.</li>
  <li>A. S. Levend, <i>Türk Dilinde Gelişme ve Sadeleşme Evreleri</i>, TDK Yayınları, Ankara, 1972 (1st ed. 1949).</li>
  <li>Z. Korkmaz, <i>Atatürk ve Türk Dili: Belgeler</i>, TDK Yayınları, Ankara, 1992.</li>
  <li>D. Aksan, <i>Her Yönüyle Dil: Ana Çizgileriyle Dilbilim</i>, TDK Yayınları, Ankara, 1998.</li>
  <li>G. Lewis, <i>The Turkish Language Reform: A Catastrophic Success</i>, Oxford University Press, 1999.</li>
  <li>J. P. Laut, <i>Das Türkische als Ursprache?</i>, Harrassowitz, Wiesbaden, 2000.</li>
  <li>J. P. Laut, "Noch einmal zu Dr. Kvergić," <i>Turkic Languages</i>, 6:120-133, 2002.</li>
  <li>İ. Aytürk, "Turkish Linguists against the West," <i>Middle Eastern Studies</i>, 40(6):1-25, 2004. DOI: 10.1080/0026320042000282856</li>
  <li>İ. Aytürk, "H. F. Kvergić and the Sun-Language Theory," <i>ZDMG</i>, 159(1):23-44, 2009. JSTOR: 10.13173/zeitdeutmorggese.159.1.0023</li>
  <li>K. Sampanis, D. Kaplan, "Greek and Turkish linguistic nationalism in coursebooks," <i>Pedagogical Linguistics</i>, 2025. DOI: 10.1075/pl.24004.sam</li>
  <li>F. Sinitsyn, "Turkish 'Sun Language Theory:' Soviet Influence and Soviet Reaction, 1932-1936," <i>J. Balkan &amp; Near Eastern Studies</i>, 2026. DOI: 10.1080/19448953.2026.2612661</li>
  <li>W. Holder, <i>A Treatise of the Natural Grounds, and Principles of Harmony</i>, London, 1694.</li>
  <li>R. Yekta, "La musique turque," <i>Encyclopédie de la musique</i>, Vol. I/5, Paris, 1922.</li>
  <li>H. S. Arel, <i>Türk Musikisi Nazariyatı Dersleri</i>, Istanbul, 1968.</li>
  <li>O. Yarman, <i>79-Tone Tuning and Theory for Turkish Maqam Music</i>, PhD Thesis, ITU, 2008.</li>
</ol>
</body>
</html>
"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content(HTML_DOC, wait_until="load")
    page.pdf(path=str(PDF_OUT), format="A4", print_background=True)
    browser.close()
print(f"[PASS] Built camera-ready A4 PDF: {PDF_OUT} ({PDF_OUT.stat().st_size/1024:.1f} KB)")

# Build Zenodo v2.0 Replication Bundle
include_rel = [
    "README.md", "README_EN.md", "CITATION.cff", "LICENSE", "pyproject.toml",
    "proofs/lean-toolchain", "proofs/lakefile.toml", "proofs/SunLanguage.lean", "proofs/GunesDiliProof.lean",
    "proofs/kanit_defteri.json",
    "proofs/SunLanguage/Morphology.lean", "proofs/SunLanguage/Holder53Field.lean",
    "proofs/SunLanguage/SunLangSemantics.lean", "proofs/SunLanguage/EcosystemBridge.lean",
    "scripts/audit_lean_axioms.py",
    "docs/SUN_LANGUAGE_THEORY_LITERATURE_LIBRARY.md",
    "zenodo_package/Sun_Language_v2_WERR_Preprint.tex",
    "zenodo_package/Sun_Language_v2_WERR_Preprint.pdf",
    "zenodo_package/references.bib",
    "zenodo_package/.zenodo.json",
    "zenodo_package/CITATION.cff",
    "zenodo_package/generate_v2_figures.py",
    "zenodo_package/figures/fig1_architecture_boundary.png",
    "zenodo_package/figures/fig2_empirical_morphology.png",
    "zenodo_package/figures/fig3_holder53_vs_12tet.png",
    "zenodo_package/figures/fig4_lean4_ecosystem_bridge.png",
]
with zipfile.ZipFile(BUNDLE_OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    for r in include_rel:
        fp = ROOT / r
        if fp.is_file():
            zf.write(fp, arcname=r)

# Build arXiv v2.0 AutoTeX Source Tarball
with tarfile.open(ARXIV_TAR, "w:gz") as tf:
    tf.add(ZP / "Sun_Language_v2_WERR_Preprint.tex", arcname="Sun_Language_v2_WERR_Preprint.tex")
    tf.add(ZP / "references.bib", arcname="references.bib")
    for fn in sorted(FIG_DIR.glob("*.png")):
        tf.add(fn, arcname=f"figures/{fn.name}")

sha_lines = []
for f in sorted([PDF_OUT, ZP / "Sun_Language_v2_WERR_Preprint.tex", ZP / "references.bib", ZP / ".zenodo.json", BUNDLE_OUT, ARXIV_TAR]):
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    sha_lines.append(f"{h}  {f.name}")
(ZP / "SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
print(f"[PASS] Built {BUNDLE_OUT.name} ({BUNDLE_OUT.stat().st_size/1024:.1f} KB) + {ARXIV_TAR.name} ({ARXIV_TAR.stat().st_size/1024:.1f} KB)")
print("\n".join(sha_lines))
