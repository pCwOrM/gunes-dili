#!/usr/bin/env python3
"""
Compile Sun Language (v2.0) Camera-Ready A4 Preprint PDF via Playwright Chromium
and build the SHA-256 verified Zenodo v2.0 replication bundle.
"""

import hashlib
import zipfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ZP = ROOT / "zenodo_package"
PDF_OUT = ZP / "Sun_Language_v2_WERR_Preprint.pdf"
BUNDLE_OUT = ZP / "zenodo_bundle_sun_language_v2.0.zip"

HTML_DOC = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Sun Language (v2.0) Preprint</title>
<style>
  @page { size: A4; margin: 22mm 20mm 22mm 20mm; }
  body {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 10.5pt;
    line-height: 1.48;
    color: #111827;
    margin: 0;
  }
  header { text-align: center; margin-bottom: 18px; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 14px; }
  h1 { font-size: 16.5pt; line-height: 1.25; margin: 0 0 10px; color: #0f172a; }
  .authors { font-size: 10.5pt; font-weight: bold; margin-bottom: 6px; }
  .affil { font-size: 8.6pt; color: #334155; line-height: 1.42; }
  .orcid { font-size: 8.2pt; color: #475569; margin-top: 5px; font-family: Consolas, monospace; }
  .meta { font-size: 8.5pt; color: #1e3a8a; margin-top: 6px; }
  .abstract {
    background: #f8fafc; border-left: 3px solid #1e3a8a; padding: 10px 14px;
    margin: 14px 0 18px; font-size: 9.6pt;
  }
  .abstract strong { display: block; margin-bottom: 4px; text-transform: uppercase; font-size: 8.5pt; letter-spacing: 0.6px; color: #1e3a8a; }
  h2 { font-size: 12pt; color: #0f172a; margin: 16px 0 6px; border-bottom: 1px solid #e2e8f0; padding-bottom: 2px; }
  h3 { font-size: 10.5pt; color: #1e293b; margin: 12px 0 4px; }
  p { margin: 0 0 8px; text-align: justify; }
  ul, ol { margin: 4px 0 10px 18px; padding: 0; }
  li { margin-bottom: 4px; }
  code { font-family: Consolas, "Courier New", monospace; font-size: 9pt; background: #f1f5f9; padding: 1px 4px; border-radius: 3px; }
  pre {
    font-family: Consolas, "Courier New", monospace; font-size: 8.4pt; line-height: 1.38;
    background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 4px;
    padding: 8px 10px; margin: 8px 0 12px; white-space: pre-wrap;
  }
  table { width: 100%; border-collapse: collapse; margin: 10px 0 14px; font-size: 9pt; }
  th, td { border: 1px solid #cbd5e1; padding: 5px 7px; text-align: left; vertical-align: top; }
  th { background: #f1f5f9; font-weight: bold; }
  .refs { font-size: 8.6pt; line-height: 1.38; }
  .refs li { margin-bottom: 3px; }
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
  <div class="meta">December 13, 2026 &middot; Open Preprint v2.0 &middot; Zenodo Concept DOI: 10.5281/zenodo.23273005 &middot; Repository: github.com/pCwOrM/gunes-dili</div>
</header>

<div class="abstract">
  <strong>Abstract</strong>
  Natural agglutinative languages such as Turkish exhibit rich suffixation chains whose surface allomorphy and syncretism induce substantial morphological ambiguity, requiring probabilistic disambiguation in computational parsers. This paper presents <b>Sun Language</b> (<i>Güneş Dili</i>) v2.0, a constructive, zero-ambiguity formal language and deterministic morphological engine verified in <b>Lean 4.21.0</b> with zero external dependencies, zero <code>sorry</code>, and zero custom axioms across <b>73 machine-checked theorems</b>. Drawing strictly on the radial root-emission motif of the historical 1935 <i>Sun-Language Theory</i> (<i>Güneş-Dil Teorisi</i>) while making zero historical monogenesis claims, Sun Language enforces a canonical consonant-final root shape <code>(C)V(CV)*C</code> and fixed two-phoneme <code>CV</code> suffixes. We construct both the surface encoder <code>encodeWord</code> and boundary-splitting decoder <code>decodeWord</code> in Lean 4 and prove exact round-trip inversion (<code>decode_encode_roundtrip</code>) as well as an exact-one consonant-cluster boundary invariant for every suffixed word (<i>n</i> &ge; 1). We further prove that the 53-Holder Comma acoustic lattice forms a prime finite field <b>F</b><sub>53</sub> generated by both the pure fifth (31/53, error &lt; 0.1 cent) and the Golden Ratio step (37/53, error &approx; 4.5 cents), verify deterministic fuel-bounded operational semantics for the companion language <b>Sun-Lang</b>, and establish a cross-ecosystem formal bridge linking Constant-Storage (<i>O</i>(1) / 24-Byte) procedural embeddings on the Complex Quadratic Boundary (&part;<i>M</i>) and <b>Z</b>/9<b>Z</b> residue rings directly to deterministic Turkish statutory indexing (<code>lean-tr-law</code>).
</div>

<h2>1. Introduction and Historical Context</h2>
<p>Modern computational morphology for agglutinative languages relies on finite-state transducers and two-level morphophonemic rules [1, 2, 3]. Because natural Turkish allows vowel harmony variants, consonant mutations, and homophonous affixes, finite-state analyzers routinely yield multiple candidate parses per word, necessitating statistical disambiguators [4] or neural subword tokenizers [5, 6] that sacrifice strict morphological compositionality.</p>
<p>We ask a clean formal question: what minimal structural constraints transform an agglutinative morphotactic grammar into a strictly bijective, zero-ambiguity regular language whose exact parse inversion can be mechanically certified in Lean 4 [7]?</p>
<p>In designing the radial root-and-ring architecture of <b>Sun Language</b>, we draw structural inspiration from the geometric motif of the 1935 <b>Sun-Language Theory</b> (<i>Güneş-Dil Teorisi</i>), introduced following Hermann Feodor Kvergić's 1935 Vienna manuscript [8] and debated at the Third Turkish Language Congress of August 1936 [9]. We state our epistemological boundary explicitly: mainstream comparative linguistics and historiography [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20] regard the historical claim of Turkish as a universal primal language (<i>Ursprache</i>) as scientifically abandoned, while documenting its pragmatic 1935-1936 role in moderating radical lexical purism (<i>tasfiyecilik</i>). <b>Sun Language v2.0 makes zero historical monogenesis, etymological, or anthropological claims.</b> It abstracts solely the radial root-kernel plus concentric suffix-ring topology as a verifiable Chomsky Type-3 formal grammar.</p>

<h2>2. Machine-Checked Zero-Ambiguity Morphology in Lean 4.21.0</h2>
<p>In v2.0, all exploratory v1.0 placeholder statements are permanently replaced by a zero-dependency, four-module Lake library (<code>proofs/SunLanguage/</code>) compiled under <code>leanprover/lean4:v4.21.0</code> and checked on every commit by an automated <code>#print axioms</code> auditor (<code>scripts/audit_lean_axioms.py</code>).</p>

<table>
  <thead>
    <tr><th>Lean 4 Module</th><th>Theorems</th><th>Key Machine-Checked Results (0 sorry, 0 custom axioms)</th></tr>
  </thead>
  <tbody>
    <tr><td><code>SunLanguage.Morphology</code></td><td><b>23</b></td><td><code>suffixed_word_exact_one_cc</code>, <code>decode_encode_roundtrip</code>, <code>encodeWord_injective</code>, <code>dfa_run_deterministic</code></td></tr>
    <tr><td><code>SunLanguage.Holder53Field</code></td><td><b>25</b></td><td>Primality of 53, <code>fifth_generates_all_53</code>, <code>phi_generates_all_53</code>, 2<sup>84</sup> &lt; 3<sup>53</sup>, 4 Makam invariants</td></tr>
    <tr><td><code>SunLanguage.SunLangSemantics</code></td><td><b>11</b></td><td><code>evalExpr_deterministic</code>, <code>evalExpr_mod53_range</code>, <code>execStmt_deterministic</code>, <code>execStmt_total</code></td></tr>
    <tr><td><code>SunLanguage.EcosystemBridge</code></td><td><b>14</b></td><td>&part;<i>M</i> norm/parity, <b>Z</b>/9<b>Z</b> ideal I<sub>3</sub>, 24-byte seed (1,272 B), <code>legal_morph_token_unambiguous</code></td></tr>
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

<p>Because every canonical root ends in a consonant with zero internal consonant clusters and every suffix has fixed shape <code>[C, V]</code>, <code>decodeWord</code> splits the surface string at its unique <code>CC</code> junction and parses all trailing <code>CV</code> pairs deterministically. Proving <code>decode_encode_roundtrip</code> certifies zero morphological ambiguity constructively; <code>dfaStep</code> and <code>dfaRun</code> further certify category-checked, strictly slot-increasing transitions (<code>dfa_step_slot_strictly_increasing</code>, <code>dfa_rejects_same_slot</code>).</p>

<h2>3. The 53-TET Finite Field F<sub>53</sub> and Turkish Makam Invariants</h2>
<p>Standard 12-TET Western tuning compromises pure intervals (its major third errs by 13.7 cents) and clashes severely with irrational ratios such as the Golden Ratio &phi; = (1 + &radic;5)/2. Following William Holder's 53-part octave division [21] and Turkish makam musicology [22, 23, 24], Sun Language maps its 53 canonical suffixes onto <i>f<sub>k</sub></i> = <i>f</i><sub>0</sub> &middot; 2<sup><i>k</i>/53</sup>.</p>
<ul>
  <li><b>Primality &amp; Generator Surjectivity:</b> 53 is certified prime (<code>holder53_no_small_divisors</code>), making <b>Z</b>/53<b>Z</b> a finite field <b>F</b><sub>53</sub>. Exact modular inverses 31 &middot; 12 &equiv; 1, 37 &middot; 43 &equiv; 1, and 17 &middot; 25 &equiv; 1 (mod 53) prove that iterating either the pure fifth (<code>fifth_generates_all_53</code>) or Golden Ratio step (<code>phi_generates_all_53</code>) hits all 53 commas without collapse.</li>
  <li><b>Exact Kernel Integer Bounds:</b> Lean certifies 2<sup>84</sup> &lt; 3<sup>53</sup> and 1000 &middot; 3<sup>53</sup> &lt; 1003 &middot; 2<sup>84</sup> (pure fifth error &lt; 0.07 cents), 1000 &middot; 2<sup>123</sup> &lt; 1000 &middot; 5<sup>53</sup> &lt; 1045 &middot; 2<sup>123</sup> (major third error &approx; 1.4 cents), and 1618<sup>53</sup> &lt; 2<sup>37</sup> &middot; 1000<sup>53</sup> &lt; 1623<sup>53</sup> (&phi; locked onto step 37/53 within ~4.5 cents).</li>
  <li><b>Makam Invariants:</b> <i>Rast</i>, <i>Hicaz</i>, <i>Hüseyni</i>, and <i>Hüzzam</i> are certified strictly monotonic, sharing the pure fifth (31/53) and octave closure (53), with the 12-comma augmented second verified for <i>Hicaz</i> and <i>Hüzzam</i>.</li>
</ul>

<h2>4. Sun-Lang Operational Semantics and Ecosystem Bridges</h2>
<p>In <code>SunLanguage.SunLangSemantics</code>, we formalize big-step expression evaluation and fuel-bounded statement execution for <b>Sun-Lang</b> (<code>gunes_lang/</code>), certifying deterministic execution (<code>execStmt_deterministic</code>), modulo-53 range safety, and finite-fuel totality. In <code>SunLanguage.EcosystemBridge</code>, we bridge Sun Language to the broader WERR Lean 4 corpus (15 original suites, 1,526 machine-checked theorems; 3,179 searchable with 4 external axiom-free libraries): Constant-Storage (<i>O</i>(1) / 24-Byte) procedural seeds on the Complex Quadratic Boundary (&part;<i>M</i>) totaling strictly 1,272 bytes for all 53 suffixes, CRT coprimality gcd(53, 9) = 1 yielding 477 collision-free joint states with the <b>Z</b>/9<b>Z</b> modular residue ring, and <code>legal_morph_token_unambiguous</code> linking deterministic root-suffix boundaries directly to Turkish statutory indexing (<code>pCwOrM/lean-tr-law</code>).</p>

<h2>5. Limitations, Scope, and Reproducibility</h2>
<p><b>Limitations &amp; Scope:</b> Zero morphological ambiguity (<code>decode_encode_roundtrip</code>) holds strictly for the synthetic canonical Sun Language grammar; natural Turkish input parsed by <code>tokenizer/gunes_dil_v4.py</code> still requires lexical disambiguation over TDK and Universal Dependencies corpora. Historical citations to the 1935 Sun-Language Theory are strictly historiographical and architectural, with zero claims regarding glottogenesis.</p>
<p><b>Data, Code &amp; Proof Availability:</b> All source code, 73 Lean 4 proofs, 27 Python tests (<code>pytest -v</code>), interactive web portals (<code>pcworm.github.io/gunes-dili/</code> and <code>/library/</code>), and the <code>scripts/audit_lean_axioms.py</code> auditor are openly available at <code>github.com/pCwOrM/gunes-dili</code> under BSL 1.1 (free for academic/non-commercial research; converts to Apache 2.0 on 2030-01-01) and archived under Zenodo Concept DOI <code>10.5281/zenodo.23273005</code>.</p>
<p><b>Competing Interests &amp; CRediT:</b> Volkan Dağlı, Bekirhan Dağlı, and Semih Salar are affiliated with ITouch Systems (Çukurova University Technopark). Related procedural synthesis and connectome methods are covered by Turkish Patent Applications TR 2026/016285 and TR 2026/016633. Zerrin Dağlı serves as an independent academic advisor at Mersin University with no commercial equity in ITouch Systems. <i>CRediT:</i> V. Dağlı (Conceptualization, Lean 4 Formalization, Software, Writing); B. Dağlı (Translation Engine &amp; DFA); D. Dağlı (Tokenizer v4, Analysis); S. Salar (Archival Research); Z. Dağlı (Academic Supervision, Review &amp; Editing).</p>

<h2>References</h2>
<ol class="refs">
  <li>N. Chomsky, "Three models for the description of language," <i>IRE Trans. Info. Theory</i>, 2(3):113-124, 1956. DOI: 10.1109/TIT.1956.1056813</li>
  <li>K. Koskenniemi, <i>Two-Level Morphology</i>, Univ. of Helsinki, Pub. No. 11, 1983.</li>
  <li>K. Oflazer, "Two-level description of Turkish morphology," <i>Literary and Linguistic Computing</i>, 9(2):137-148, 1994.</li>
  <li>H. Sak, T. Güngör, M. Saraçlar, "Turkish Language Resources: Morphological Parser, Disambiguator and Web Corpus," <i>GoTAL 2008</i>, LNCS 5221, pp. 417-427.</li>
  <li>R. Sennrich, B. Haddow, A. Birch, "Neural Machine Translation of Rare Words with Subword Units," <i>ACL 2016</i>, pp. 1715-1725.</li>
  <li>T. Kudo, "Subword Regularization," <i>ACL 2018</i>, pp. 66-75.</li>
  <li>L. de Moura, S. Ullrich, "The Lean 4 Theorem Prover and Programming Language," <i>CADE 28</i>, LNCS 12699, pp. 625-635, 2021.</li>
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
  <li>İ. Aytürk, "H. F. Kvergić and the Sun-Language Theory," <i>ZDMG</i>, 159(1):23-44, 2009. DOI: 10.13173/zeitdeutmorggese.159.1.0023</li>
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

include_rel = [
    "README.md", "README_EN.md", "CITATION.cff", "LICENSE", "pyproject.toml",
    "proofs/lean-toolchain", "proofs/lakefile.toml", "proofs/SunLanguage.lean", "proofs/GunesDiliProof.lean",
    "proofs/SunLanguage/Morphology.lean", "proofs/SunLanguage/Holder53Field.lean",
    "proofs/SunLanguage/SunLangSemantics.lean", "proofs/SunLanguage/EcosystemBridge.lean",
    "scripts/audit_lean_axioms.py",
    "docs/SUN_LANGUAGE_THEORY_LITERATURE_LIBRARY.md",
    "zenodo_package/Sun_Language_v2_WERR_Preprint.tex",
    "zenodo_package/Sun_Language_v2_WERR_Preprint.pdf",
    "zenodo_package/references.bib",
    "zenodo_package/.zenodo.json",
    "zenodo_package/CITATION.cff",
]
with zipfile.ZipFile(BUNDLE_OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    for r in include_rel:
        fp = ROOT / r
        if fp.is_file():
            zf.write(fp, arcname=r)

sha_lines = []
for f in sorted([PDF_OUT, ZP / "Sun_Language_v2_WERR_Preprint.tex", ZP / "references.bib", ZP / ".zenodo.json", BUNDLE_OUT]):
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    sha_lines.append(f"{h}  {f.name}")
(ZP / "SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
print(f"[PASS] Built {BUNDLE_OUT.name} ({BUNDLE_OUT.stat().st_size/1024:.1f} KB) + SHA256SUMS.txt")
print("\n".join(sha_lines))
