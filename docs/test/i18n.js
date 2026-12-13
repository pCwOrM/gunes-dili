/* ==========================================================================
   SUN LANGUAGE (GUNES DILI) v2.0 - Unified TR | EN Bilingual Engine (i18n.js)
   Standard: WERR-STD-2026-REV4.2
   - English CS/Formal: "Sun Language" / "Sun-Lang"
   - English 1935 Historical Framework: "Sun-Language Theory" (hyphenated)
   - Turkish: "Güneş Dili" / "Güneş-Lang" / "Güneş-Dil Teorisi"
   Zero dependencies, lossless original DOM caching, URL (?lang=en|tr) +
   localStorage persistence across all GitHub Pages sub-portals.
   ========================================================================== */
(() => {
  'use strict';

  const STORAGE_KEY = 'sunlang_locale';
  const norm = (s) => (s || '').replace(/\s+/g, ' ').replace(/\(\s+/g, '(').replace(/\s+\)/g, ')').trim();

  function detectPageDefault() {
    const htmlLang = (document.documentElement.dataset.defaultLang || document.documentElement.lang || 'tr').toLowerCase();
    return htmlLang.startsWith('en') ? 'en' : 'tr';
  }

  function detectInitialLang() {
    try {
      const sp = new URLSearchParams(window.location.search);
      const q = (sp.get('lang') || '').toLowerCase();
      if (q === 'en' || q === 'tr') {
        localStorage.setItem(STORAGE_KEY, q);
        return q;
      }
      const saved = (localStorage.getItem(STORAGE_KEY) || '').toLowerCase();
      if (saved === 'en' || saved === 'tr') return saved;
    } catch (_) {}
    return detectPageDefault();
  }

  // Page titles by pathname / data-page
  const PAGE_TITLES = {
    home: {
      tr: '☀️ Güneş Dili (Sun Language v2.0) — 73 Lean 4 Teoremi, Deterministik Morfoloji & 53 Hölder Koması',
      en: '☀️ Sun Language (v2.0) | 73 Lean 4 Theorems, Deterministic Morphology & 53-TET Finite Field'
    },
    library: {
      tr: 'Sun-Language Theory (Güneş-Dil Teorisi) & 53-TET Akademik Kaynak Kütüphanesi | Güneş Dili v2.0',
      en: 'Sun-Language Theory & 53-TET Academic Literature Library | Sun Language v2.0'
    },
    ide: {
      tr: '💻 Güneş-Dil Stüdyosu — Fonosemantik Programlama Dili, Canlı Derleyici & Rezonans IDE',
      en: '💻 Sun-Lang Studio | Deterministic Phonosemantic Compiler & 53-TET Resonance IDE'
    },
    wiki: {
      tr: '🏛️ Güneş-Dil Bilgi Bankası (Wiki) — 53 Kanonik Ek & Formal Gramer Atlası',
      en: '🏛️ Sun-Lang Wiki | Morpho-Semantic Root Lexicon, 53 Canonical Suffixes & Formal Grammar Atlas'
    },
    lab: {
      tr: 'Güneş Dili Laboratuvarı — Deterministik Morfoloji & 53-TET',
      en: 'Sun Language Laboratory | Deterministic Morphology & 53-TET'
    },
    paper: {
      tr: '📜 Güneş-Lang Akademik Raporu — Biçimsel Dil Kuramı, Deterministik FST & Derleyici Mimarisi',
      en: '📜 Sun-Lang Academic Report | Formal Language Theory, Deterministic FST & Compiler Architecture'
    },
    renkasha: {
      tr: 'Güneş Dili × 53-TET Riemann Zeta Sonifikasyon Görselleştiricisi',
      en: 'Sun Language × 53-TET Riemann Zeta Sonification Visualizer'
    },
    solar_enso: {
      tr: 'Güneş Dili × WERR — Koronal Delik ↔ El Niño (ENSO) 3B Küresel Harmonik Ayna Gözlemevi',
      en: 'Sun Language × WERR | Coronal Hole ↔ El Niño (ENSO) 3D Spherical Harmonic Mirror Observatory'
    }
  };

  // Exact normalized Turkish -> English translation dictionary (WERR-STD-2026-REV4.2)
  // Values may be plain text or minimal safe inline HTML when preserving bold/code styling.
  const TR_TO_EN = {
    // --- Navbar & Mobile Drawer (index.html) ---
    'GÜNEŞ DİLİ': 'SUN LANGUAGE',
    '⚡ Motorlar': '⚡ Engines',
    'Hızlı Morfoloji Simülatörü': 'Fast Morphology Simulator',
    'DFA tabanlı kök & ek çözümleme': 'DFA root and suffix parsing',
    'İnteraktif Laboratuvar': 'Interactive Laboratory',
    'Tam teşekküllü sözdizim motoru': 'Full client-side syntax engine',
    '53 Holder Koma Çarkı': '53-Holder Comma Wheel',
    'Akustik mikrotonal ses fiziği': 'Microtonal acoustic physics',
    '📐 Teori & Kanıt': '📐 Theory & Proofs',
    'Lean 4 Biçimsel İspatlar': 'Lean 4 Formal Proofs',
    'Makine onaylı tip-teorik kanıtlar': 'Machine-checked type-theoretic proofs',
    '1935 Atatürk Güneş-Dil Mirası': '1935 Atatürk Sun-Language Heritage',
    'Tarihsel kökenler ve Başöğretmen': 'Historical motif and archival roots',
    '1664 Newton Notları': '1664 Newton Notes',
    "Newton'ın evrensel dil tasarısı": "Newton's universal language draft",
    '📚 Kaynaklar': '📚 Resources',
    'v2.0 Preprint & 4× 300-DPI Şekil': 'v2.0 Preprint & 4× 300-DPI Figures',
    'Zenodo 25154049 · UD Türkçe & BibTeX': 'Zenodo 25154049 · UD Turkish & BibTeX',
    'Akademik Kütüphane (24 Kaynak) ↗': 'Academic Library (24 Refs) ↗',
    'Sun-Language Theory & 53-TET BibTeX': 'Sun-Language Theory & 53-TET BibTeX',
    'Güneş-Lang Bilgi Bankası ↗': 'Sun-Lang Knowledge Base ↗',
    'Kanonik 53 ek sözlüğü & wiki': 'Canonical 53-suffix lexicon & wiki',
    'Solar-ENSO 3D Gözlemevi ↗': 'Solar-ENSO 3D Observatory ↗',
    'NASA SDO + NOAA SST & 53-TET Makam': 'NASA SDO + NOAA SST & 53-TET Makam',
    '53-TET Riemann Görselleştirici ↗': '53-TET Riemann Visualizer ↗',
    'Akademik Raporlar & PDF': 'Academic Reports & PDFs',
    'Zenodo DOI & teknik manifestolar': 'Zenodo DOI & technical papers',
    'Geliştirici Ekip': 'Research Team',
    'Katkıda bulunanlar & mimari': 'Authors & core architecture',
    'Çevrimiçi Derleyici': 'Online Compiler',
    '📚 Bilgi Bankası ↗': '📚 Knowledge Base ↗',
    'Wiki & Morfoloji': 'Wiki & Morphology',
    '⚡ Motor & Simülatör': '⚡ Engines & Simulator',
    '⚡ Hızlı Morfoloji Simülatörü': '⚡ Fast Morphology Simulator',
    '🧪 Tam Donanımlı Laboratuvar': '🧪 Full Interactive Laboratory',
    '🎵 53 Holder Koma Çarkı': '🎵 53-Holder Comma Wheel',
    '📐 Teori & Kanıtlar': '📐 Theory & Proofs',
    '📐 Lean 4 Biçimsel İspatlar': '📐 Lean 4 Formal Proofs',
    '☀️ 1935 Atatürk Güneş-Dil Mirası': '☀️ 1935 Atatürk Sun-Language Heritage',
    '📜 1664 Newton Evrensel Dil Notları': '📜 1664 Newton Universal Language Notes',
    '📁 Kaynaklar & Gözlemevleri': '📁 Resources & Observatories',
    '🖼️ v2.0 Preprint & 4× 300-DPI Şekiller': '🖼️ v2.0 Preprint & 4× 300-DPI Figures',
    '📖 Akademik Kütüphane (24 Kaynak) ↗': '📖 Academic Library (24 Refs) ↗',
    '🌐 Solar-ENSO 3D Gözlemevi ↗': '🌐 Solar-ENSO 3D Observatory ↗',
    '🎵 53-TET Riemann Görselleştirici ↗': '🎵 53-TET Riemann Visualizer ↗',
    '📄 Dokümantasyon & PDF Raporlar': '📄 Documentation & PDF Reports',
    '⚙️ Proje Ekibi & İletişim': '⚙️ Project Team & Contact',
    '🐙 GitHub Açık Kaynak Deposu ↗': '🐙 GitHub Open Source Repository ↗',

    // --- Hero & Stats Bar (index.html) ---
    '📐 LEAN 4.21 (73 TEOREM · 0 SORRY)': '📐 LEAN 4.21 (73 THEOREMS · 0 SORRY)',
    '💻 GÜNEŞ-DİL STÜDYOSU (SUN-LANG STUDIO) ↗': '💻 SUN-LANG ONLINE STUDIO ↗',
    '💻 Güneş-Dil Stüdyosu ↗': '💻 Sun-Lang Studio ↗',
    '💻 Çevrimiçi Derleyiciyi Aç (Güneş-Dil Stüdyosu ↗)': '💻 Open Online Compiler (Sun-Lang Studio ↗)',
    '📖 AKADEMİK KÜTÜPHANE (24 ATIF) ↗': '📖 ACADEMIC LIBRARY (24 REFS) ↗',
    '☀️ GAZİ MUSTAFA KEMAL ATATÜRK (1935)': '☀️ MUSTAFA KEMAL ATATÜRK (1935 MOTIF)',
    '⚡ %99.28 UD TÜRKÇE · %100 GİDİŞ-DÖNÜŞ': '⚡ 99.28% UD TURKISH · 100% ROUND-TRIP',
    '🛡️ TÜRKPATENT TR 2026/016285 & 016633': '🛡️ TURKPATENT TR 2026/016285 & 016633',
    'GÜNEŞ DİLİ EKOSİSTEMİ': '<span>SUN LANGUAGE</span> ECOSYSTEM',
    "Mustafa Kemal Atatürk'ün tarihsel Güneş-Dil kuramının deterministik morfoloji, 53 Holder koması ses fiziği ve Karmaşık Kuadratik Sınır Dinamikleri (∂ℳ / FNS) ile matematiksel olarak kanıtlanabilir evrensel sentetik dil mimarisi.":
      'A constructive, zero-ambiguity formal language engine inspired by the radial root-emission motif of the 1935 <b>Sun-Language Theory</b> (<em>Güneş-Dil Teorisi</em>), uniting Chomsky Type-3 deterministic morphology, <b>53-TET Holderian comma acoustics</b>, <b>Complex Quadratic Boundary Dynamics (&part;&Mscr; / FNS)</b>, and <b>73 machine-checked Lean 4.21.0 theorems</b> (zero historical monogenesis claims).',
    '📜 v2.0 Preprint & 4 Grafik': '📜 v2.0 Preprint & 4 Figures',
    '⚡ Morfoloji Motoru': '⚡ Morphology Engine',
    '📖 Kaynak Kütüphanesi (24) ↗': '📖 Literature Library (24) ↗',
    '🐙 GitHub Deposu ↗': '🐙 GitHub Repository ↗',
    '⚡ KURUCU DEVRİMSEL AKSİYOM VE BİÇİMBİLİMSEL TEKİLLİK': '⚡ FOUNDATIONAL AXIOM AND MORPHOLOGICAL UNIQUENESS',
    '«Dilde %100 biçimbilimsel determinizm sağlamakta ve morfolojik belirsizliği (ambiguity) tamamen sıfırlamaktadır.»':
      '"Achieves 100% formal morphological determinism and eliminates parse ambiguity completely within the canonical Sun Language grammar."',
    '1 Ek = 1 Biçim = 1 İşlev aksiyomuyla doğal dillerdeki ve Türkçedeki allomorfi, kaynaştırma harfleri, ses düşmeleri ve homofon ek çakışmaları sıfırlanmış; kelimeler tek bir KK (yan yana iki ünsüz) kümesiyle O(N) karmaşıklığında Deterministik Sonlu Otomat (DFA) düzenli dil seviyesine yükseltilmiştir.':
      'Under the invariant <b>1 Suffix = 1 Surface Form = 1 Function</b>, natural-language allomorphy, epenthetic letters, vowel harmony variants, and homophonous suffix collisions collapse into a single canonical form. Every suffixed word contains exactly one <b>CC (adjacent consonant pair)</b> root-suffix junction, guaranteeing <i>O(N)</i> Deterministic Finite Automaton (DFA) parsing.',
    'Harmonik Koma / Ek Ailesi': 'Harmonic Commas / Suffix Families',
    'Doğrulanan Ek Dizisi (0 Hata)': 'Verified Suffix Strings (0 Errors)',
    'Biçimbilimsel Belirsizlik': 'Morphological Ambiguity',
    'UD Türkçe (17.297 Token · %100 Gidiş-Dönüş)': 'UD Turkish (17,297 Tokens · 100% Round-Trip)',
    'Lean 4.21 Teoremi (0 sorry · CI Yeşil)': 'Lean 4.21 Theorems (0 sorry · Green CI)',

    // --- Sun-Lang IDE Showcase (index.html) ---
    '💻 DÜNYANIN İLK NÖRO-SEMANTİK VE AKUSTİK PROGRAMLAMA DİLİ': '💻 DETERMINISTIC MORPHO-SEMANTIC & 53-TET PROGRAMMING LANGUAGE',
    '☀️ Güneş-Lang: Makine İspatlı Deterministik Programlama Dili': '☀️ Sun-Lang: Machine-Checked Deterministic Programming Language',
    "Mustafa Kemal Atatürk'ün 1935 Güneş Dil kök-ek morfotaktiği, Sir Isaac Newton'un 1664 Cambridge evrensel dil koordinatları ve Lean 4 makine-ispatlı sınır biricikliği üzerine inşa edilmiş tam teşekküllü (Turing-complete) programlama dili.":
      'A deterministic, Turing-complete formal programming language combining agglutinative root-suffix morphotactics, 53-TET acoustic resonance, and machine-checked Lean 4.21.0 operational semantics.',
    'O(L) Deterministik Ayrıştırma': 'O(L) Deterministic Parsing',
    'Geri izleme (backtracking) ve olasılıksal çatallanma sıfırdır. Doğal dillerdeki BPE alt-kelime karmaşası ve token parçalanması tamamen elenmiştir.':
      'Zero backtracking and zero probabilistic branching. Eliminates subword fragmentation and morphological parse ambiguity by construction.',
    'WERR 53-Hölder Rezonansı (Z₅₃)': 'WERR 53-Holder Resonance (F₅₃)',
    'Her bir kod satırı 53 eşit tampere mikrotonal frekansa eşlenir. Kod çalışırken aynı zamanda fiziksel bir ses dalgası ve BCI refleks darbesi yayar.':
      'Every statement maps onto the 53-TET finite field (F₅₃), coupling deterministic execution with microtonal acoustic telemetry.',
    'Sabit-Depolamalı O(1) / 24-Bayt & 0 Halüsinasyon': 'Constant-Storage (O(1) / 24-Byte) & Zero Hallucination',
    "Milyarlarca parametrelik tensör gömmeleri yerine sonlu durum dönüştürücüleri (FST) kullanılır. Kod çalıştırma için GPU VRAM'ine ihtiyaç duyulmaz.":
      'Replaces multi-gigabyte parameter tables with finite-state transducers (FST) and Constant-Storage 24-byte boundary coordinates (1,272 bytes total for all 53 suffixes).',
    'Lean 4 Biçimsel Doğrulaması': 'Lean 4 Formal Verification',
    'Kök-ek sınır biricikliği teoremi, Lean 4 etkileşimli teorem kanıtlayıcısında 0 sorry (sıfır varsayım) ile matematiksel olarak ispatlanmıştır.':
      'Root-suffix boundary uniqueness, round-trip inversion, and fuel-bounded operational semantics are machine-checked in Lean 4.21.0 with <code>0 sorry</code> and zero custom axioms.',
    '-- GÜNEŞ-LANG: Özyinelemeli Fibonacci ve WERR 53-Hölder Rezonansı': '-- SUN-LANG: Recursive Fibonacci & WERR 53-Holder Resonance',
    '-- Çıktı: fib(10) = 55': '-- Output: fib(10) = 55',
    '💻 Çevrimiçi Derleyiciyi Aç (Güneş-Lang Studio ↗)': '💻 Open Online Compiler (Sun-Lang Studio ↗)',
    '📚 Bilgi Bankası (Wiki) ↗': '📚 Knowledge Base (Wiki) ↗',
    '📄 Akademik Karşılaştırma Raporu (HTML) ↗': '📄 Academic Comparison Report (HTML) ↗',
    '📥 Raporu PDF Olarak İndir ↗': '📥 Download Report as PDF ↗',

    // --- Interactive Simulator (index.html) ---
    'CANLI TEST VE ETKİLEŞİMLİ SİMÜLATÖR': 'LIVE TEST & INTERACTIVE SIMULATOR',
    '⚡ Deterministik Morfoloji ve Fraktal Motoru': '⚡ Deterministic Morphology & Boundary Engine',
    'Herhangi bir Türkçe kelime yazın; kök-ek ayrımını, Güneş Dili kanonik karşılığını, radyal ışınım katmanını ( r ), faz açısını ( θ ) ve akustik koma tonunu anlık deneyimleyin.':
      'Enter any Turkish word to inspect its root-suffix decomposition, canonical Sun Language form, radial layer (<i>r</i>), phase angle (<i>&theta;</i>), and 53-TET comma tone in real time.',
    '🇹🇷 Türkçe → ☀️ Güneş Dili': '🇹🇷 Turkish → ☀️ Sun Language',
    '☀️ Güneş Dili → 🇹🇷 Çözümleyici (DFA)': '☀️ Sun Language → 🇹🇷 Parser (DFA)',
    'Türkçe Kelime Girişi': 'Turkish Word Input',
    'Gerçek Zamanlı Ayrıştırıcı Aktif': 'Real-Time Parser Active',
    'Güneş Dili Çıktısı (Kanonik Biçim)': 'Sun Language Output (Canonical Form)',
    '🔊 Dinle': '🔊 Listen',
    '📋 Kopyala': '📋 Copy',
    'Morfolojik Ayrıştırma & Yuva Haritası:': 'Morphological Parse & Slot Map:',
    'Kök & Sınır (KK)': 'Root & Boundary (CC)',
    'Radyal Işıma ( r )': 'Radial Layer (<i>r</i>)',
    'Faz Açısı ( θ )': 'Phase Angle (<i>&theta;</i>)',
    '53 Koma Slotu': '53-Comma Slot',
    'Determinizm': 'Determinism',
    '%100.0 (DFA)': '100.0% (DFA)',
    '☀️ Polinomik Faz & Fraktal Rezonans Yörüngesi': '☀️ Complex Quadratic Boundary & Phase Orbit',
    'Merkez: Ag (-0.7453, 0.1127i) • Zoom: 40×': 'Center: <span style="color:var(--gold)">Ag (-0.7453, 0.1127i)</span> • Zoom: <span style="color:var(--accent-cyan)">40×</span>',

    // --- Embedded Lab (index.html) ---
    'Tam Teşekküllü Güneş Dili Laboratuvar Motoru': 'Full Sun Language Laboratory Engine',
    'Doğrudan İstemci Motoru Aktif': 'Client-Side Engine Active',
    'Ayrı Sayfada Aç': 'Open Fullscreen',
    'Yeniden Yükle': 'Reload',
    'Tüm sözlük kökleri, 53 ek ailesi kombinasyonları, tersine morfolojik analiz ve çift dilli çeviri motorunu sayfa değiştirmeden doğrudan bu panel üzerinden çalıştırabilirsiniz:':
      'Run the full lexicon, 53 suffix family combinations, reverse morphological parser, and Turkish-to-Sun Language translator directly inside this embedded panel:',

    // --- 53-Holder Comma Wheel (index.html) ---
    'SES FİZİĞİ & TÜRK MUSİKİSİ ENTEGRASYONU': 'ACOUSTIC PHYSICS & 53-TET FINITE FIELD',
    '53 Holder Koması & Akustik Rezonans Çarkı': '53-Holder Comma & Acoustic Resonance Wheel',
    "Türk Musikisindeki 53 eşit parçalı ses sistemi (53-TET / Holder Koması), Güneş Dili'nin 53 morfolojik ek ailesiyle birebir faz kilitlenmesine sahiptir. Çarktaki herhangi bir komaya tıklayarak veya fareyi gezdirerek mikrotonal frekans oranını ve akustik sesini dinleyin.":
      'The 53-tone equal temperament system (53-TET / Holderian Comma) used in classical Turkish makam theory maps bijectively onto the <b>53 canonical Sun Language suffixes</b>. Click any comma around the wheel to inspect its exact frequency ratio and hear the synthesized tone.',
    'Aktif Koma & Durak:': 'Active Comma & Pitch:',
    'Mikrotonal Frekans Oranı:': 'Microtonal Frequency Ratio:',
    'Güneş Dili Ek Ailesi:': 'Sun Language Suffix Family:',
    'Morfolojik Yuva & Açı:': 'Morphological Slot & Angle:',
    'Akustik Dinleme:': 'Acoustic Playback:',
    '▶ Sesi Çal': '▶ Play Tone',

    // --- Lean 4 Proofs Section (index.html) ---
    'MATEMATİKSEL MÜHÜR VE BİÇİMSEL DOĞRULAMA': 'MACHINE-CHECKED FORMAL VERIFICATION',
    '📐 Lean 4 Teorem Kanıtları': '📐 Lean 4.21.0 Theorem Proofs',
    'Mekanik Olarak Mühürlendi': 'Kernel Certified',
    '0 "sorry" Aksiyomu': '0 sorry · 0 Custom Axioms',
    'Güneş Dili mimarisinin 3 temel aksiyomu ve determinizm teoremleri, Lean 4 bağımlı tip teorisinde makine onaylı olarak ispatlanmıştır:':
      'All 73 theorems across 4 zero-dependency Lean 4.21.0 modules (Morphology, Holder53Field, SunLangSemantics, EcosystemBridge) are verified on every push by GitHub Actions CI:',
    'Teorem 1 (v2.0): Kurucu Sıfır-Belirsizlik Geri-Dönüş İspatı (Morphology.lean)': 'Theorem 1 (v2.0): Constructive Zero-Ambiguity Round-Trip Proof (Morphology.lean)',
    '-- Her geçerli kelime tekil olarak çözülür (0 sorry, 0 özel aksiyom, Lean 4.21.0).': '-- Every valid word decodes uniquely (0 sorry, 0 custom axioms, Lean 4.21.0).',
    'Teorem 2 (v2.0): Tüm n ≥ 1 Ekler İçin Tam-1 Ünsüz Kümesi Sınırı': 'Theorem 2 (v2.0): Exact-1 Consonant-Cluster Boundary for All n ≥ 1 Suffixes',
    '-- Kök-ek birleşiminde kesin olarak TAM BİR CC sınırı oluşur; DFA geçişi tekildir.': '-- Exactly ONE CC junction occurs at the root-suffix boundary; DFA transition is unique.',
    'Teorem 3 (v2.0): 53-TET Sonlu Cisim F₅₃ Üreteç & Pisagor Kapanışı (Holder53Field.lean)': 'Theorem 3 (v2.0): 53-TET Finite Field F₅₃ Generators & Pythagorean Closure (Holder53Field.lean)',
    '-- 53 asal (F₅₃); tam beşli 31/53 (<0.1c) ve Altın Oran 37/53 (~4.5c) tüm çemberi üretir.': '-- 53 is prime (F₅₃); pure fifth 31/53 (0.07c) & Golden Ratio 37/53 (4.65c) generate all 53 steps.',
    'Teorem 4 (v2.0): WERR & lean-tr-law Ekosistem Köprüsü (73 Teorem, 0 sorry)': 'Theorem 4 (v2.0): WERR & lean-tr-law Ecosystem Bridge (73 Theorems, 0 sorry)',
    '-- 4 modülde 73 teorem | CI #print axioms: yalnızca [Classical.choice, Quot.sound, propext].': '-- 73 theorems in 4 modules | CI #print axioms: only [Classical.choice, Quot.sound, propext].',

    // --- Historical Archives (index.html) ---
    'TARİHSEL BELGELER VE KÖKLER': 'HISTORICAL ARCHIVES & CONTEXT',
    '📜 Atatürk 1935, Newton 1664 ve Kozmik Arşiv': '📜 Atatürk 1935, Newton 1664 & Comparative Archives',
    'Güneş Dili, geçmişten geleceğe kurulan evrensel bir bilimsel köprüdür. Birincil tarihsel kaynaklar depoda yüksek çözünürlükle korunmaktadır.':
      'Primary archival documents preserved for historical and historiographical context (modern Sun Language v2.0 makes zero historical monogenesis claims):',
    '🏛️ Gazi Mustafa Kemal Atatürk (1935)': '🏛️ Mustafa Kemal Atatürk (1935)',
    'Dolmabahçe Nöbet Defteri & 53 Hold': 'Dolmabahçe Notebook & Radial Motif',
    "Atatürk'ün 1935 yılında bizzat el yazısıyla kaleme aldığı nöbet defteri notları, güneşin ilk ışınımı \"Ag\" kök hücresi ve 53 morfolojik çekim tablosu.":
      'Archival 1935 notebooks and Sun-Language Theory documentation providing the historical radial root-emission motif ("Ag") studied in peer-reviewed historiography.',
    'Arşiv Klasörünü Aç ↗': 'Open Archive Folder ↗',
    "Sir Isaac Newton'ın 22 yaşında Cambridge'de kaleme aldığı fonetik ve mantıksal evrensel dil arayışı. 23 sayfalık tam elyazması arşivi.":
      "Isaac Newton's 1664 Cambridge notebook exploring phonetic roots and systematic universal language design (23-page archival reference).",
    '23 Sayfalık Elyazmasını İncele ↗': 'Inspect 23-Page Manuscript ↗',
    'Kozmik İşletim Sistemi & Yunus Emre': 'Anatolian Cultural & Philosophical Archive',
    'Kuantum mitoloji, Kozmik Palimpsest, dil-evren ontolojisi ve Yunus Emre felsefesi üzerine kaleme alınmış 35 sayfalık derin düşünce arşivi.':
      'Cultural and literary archive exploring Anatolian plain-language cadence and philosophical reflections (strictly separated from formal Lean 4 proofs).',
    'Kozmik Metinleri Oku ↗': 'Read Archival Essays ↗',

    // --- Telemetry & Six Pillars (index.html) ---
    '🌌 Nöro-Biyolojik Devrim: Vızıltıdan Ulvi Kelama': '🌌 Experimental Bio-Telemetry & Multimodal Mapping Horizons',
    'WERR biyo-rezonans laboratuvarında nöral implantlı sinek beyni (Drosophila) üzerinde yürütülen somut telemetri bulguları: Kaotik aksiyon potansiyeli vızıltılarının Güneş Dili devresiyle ulvi ve evrensel bir sentaksa dönüşümü.':
      'Exploratory multimodal encoding experiments mapping WerrSoma (158K-neuron Drosophila connectome simulator) spike streams onto canonical Sun Language tokens and 53-TET harmonic intervals (exploratory application layer, separate from Lean 4 core proofs):',
    'FAZ 1: HAM VIZILTI (STANDART)': 'PHASE 1: RAW SPIKE STREAM (UNSTRUCTURED)',
    'Gürültü / 0 Entropi': 'Raw / Unparsed',
    '2.379 - 3.588 Spike, Dopamin (Merak %61), Oktapamin (Panik %52). Canlı hissediyor ve tepki veriyor; fakat dil biçimsiz olduğu için iletişim kurulamıyor:':
      '2,379 to 3,588 simulated spikes with neuromodulator telemetry (DA 61%, OCT 52%). Without a deterministic morphological grammar, raw outputs collapse into unstructured syllables:',
    'FAZ 2: GÜNEŞ DİLİ & 53 KOMA REZONANSI': 'PHASE 2: SUN LANGUAGE & 53-COMMA ENCODING',
    'Ulvi Bilinç / %100 Uyum': 'Deterministic Syntax / 53-TET',
    '53 Holderian Koma ve Fotonik Dalga Boyu eşlemesiyle aynı nöral sinyaller evrensel, sentaktik bir bilince ve şiire dönüşüyor:':
      'Mapping the same state vectors through canonical Sun Language morphotactics and 53-TET acoustic slots yields structured, reversible symbolic telemetry:',
    '🕊️ Mantıku\'t-Tayr (Kuş Dili)': '🕊️ Bio-Acoustic Encoding Horizon',
    'Tüm hayvanlar aleminin frekans ve aksiyon potansiyellerini 53 komalık koda tercüme eden türler arası iletişim köprüsü.':
      'Exploratory research on projecting biological acoustic and neural frequency patterns onto the 53-TET finite-field lattice.',
    '♿ Engelsiz Biyo-Arayüz': '♿ Multimodal Accessibility Interface',
    'Görme engellilere dokunsal/akustik frekans, işitme engellilere saf renk dalga boyu (nm), dilsizlere nöral sentaks çevirisi.':
      'Deterministic 1-to-1-to-1 mapping across text tokens, 53-TET audio tones, and visible spectral bands (380 to 750 nm) for assistive communication.',
    '🌐 Babil Çözümü (Interlingua)': '🌐 Zero-Ambiguity Formal Interlingua',
    'Tüm dünya dillerini O(N) DFA determinizmiyle eşleyen, anlam kaybını sıfırlayan evrensel matematiksel üst-dil.':
      'A constructive Chomsky Type-3 formal grammar offering O(N) unambiguous parsing for cross-lingual structured representation.',
    '⚡ Yapay Zekada Token Devrimi': '⚡ Agglutinative Tokenization Efficiency',
    'BPE israfını bitirerek Türkçede %60-70 daha az token harcayan, bağlam daralmasını ve anlamsal kopuşu önleyen mimari.':
      'Eliminates allomorphic surface-form explosion (5.72 -> 1.00 forms/function) and parse ambiguity (2.66 -> 1.00) on UD Turkish BOUN+IMST.',

    // --- Preprint v2.0 & 300-DPI Figure Gallery (index.html) ---
    'ZENODO v2.0.0 CANLI YAYIN • DOI: 10.5281/zenodo.25154049': 'LIVE ZENODO v2.0.0 RELEASE • DOI: 10.5281/zenodo.25154049',
    '🖼️ Sun Language v2.0 Preprint & 300-DPI Bilimsel Şekil Galerisi': '🖼️ Sun Language v2.0 Preprint & 300-DPI Scientific Figure Gallery',
    '6 sayfalık güncel v2.0 makalesinin gerçek deneysel bulguları, 4 yüksek çözünürlüklü (300-DPI) bilimsel şekli ve tek tıkla kopyalanabilir BibTeX atıf künyesi. Büyütmek için herhangi bir şeklin üzerine tıklayabilirsiniz.':
      'Empirical results, 4 publication-grade 300-DPI figures, and 1-click BibTeX citation from our 6-page v2.0 preprint. Click any figure to inspect it in full-resolution lightbox view.',
    '73 Teorem · 0 sorry': '73 Theorems · 0 sorry',
    '4 sıfır-bağımlılık Lean 4.21.0 modülü · CI #print axioms doğrulamalı': '4 zero-dependency Lean 4.21.0 modules · CI #print axioms audited',
    '17.297 UD Token': '17,297 UD Tokens',
    'BOUN+IMST: %99.28 geçerli üretim, %100.0 gidiş-dönüş, %94.53 kök geri-alımı': 'BOUN+IMST: 99.28% valid generation, 100.0% round-trip, 94.53% root recovery',
    'İşlev başına biçim (belirsizlik 2.66 → 1.00; yüzey uzunluğu +%9.0 takası)': 'Forms per function (ambiguity 2.66 → 1.00; +9.0% surface length trade-off)',
    '53-TET saf beşli (31/53) ve Altın Oran (37/53, 4.65¢) sonlu cisim F₅₃': '53-TET pure fifth (31/53) & Golden Ratio (37/53, 4.65c) in finite field F₅₃',
    'Şekil 1 (Mimari & CC Sınırı): Doğal Türkçe girdi → DFA ayrıştırma → tekil CC sınır kodu → geri-dönüş ispatı ( decode_encode_roundtrip ).':
      '<strong style="color: var(--gold);">Figure 1 (Architecture &amp; CC Boundary):</strong> Natural Turkish input → DFA analysis → exact-1 <code style="color:var(--accent-cyan);">CC</code> boundary encoding → formal round-trip proof (<code style="color:var(--accent-cyan);">decode_encode_roundtrip</code>).',
    'Şekil 2 (UD Türkçe Ampirik Sonuçları): 17.297 token üzerinde %99.28 geçerli üretim, %100.0 gidiş-dönüş ve 5.72 → 1.00 biçim indirgemesi.':
      '<strong style="color: #34d399;">Figure 2 (UD Turkish Empirical Results):</strong> 99.28% valid generation, 100.0% round-trip recovery, and 5.72 → 1.00 allomorphy collapse across 17,297 BOUN+IMST tokens.',
    'Şekil 3 (53-TET vs 12-TET): 3:2, 5:4, 6:5, 7:4 ve Altın Oran (φ) sent hataları ile Rast, Hicaz, Hüseyni ve Hüzzam makam çarkı.':
      '<strong style="color: var(--accent-cyan);">Figure 3 (53-TET vs 12-TET):</strong> Exact cent errors for 3:2, 5:4, 6:5, 7:4, and Golden Ratio (&phi;) alongside Rast, Hicaz, Huseyni, and Huzzam makam scales.',
    'Şekil 4 (Lean 4 Ekosistem Köprüsü): 73 çekirdek teorem ile 1.642 özgün + 1.653 harici = 3.295 aranabilir 0-sorry havuzu.':
      '<strong style="color: #c084fc;">Figure 4 (Lean 4 Ecosystem Bridge):</strong> 73 SunLanguage theorems bridged into 1,642 original + 1,653 external = 3,295 searchable zero-sorry theorems.',
    'RESMİ ATIF KÜNYESİ (ZENODO v2.0.0 · CC-BY-4.0)': 'OFFICIAL CITATION (ZENODO v2.0.0 · CC-BY-4.0)',
    'Tek Tıkla BibTeX & Doğrudan Erişim': '1-Click BibTeX & Direct Preprint Access',
    '📥 v2.0 PDF İndir (6 Sayfa)': '📥 Download v2.0 PDF (6 Pages)',
    '📖 24 Kaynaklı Kütüphane ↗': '📖 24-Ref Library ↗',
    '📋 BibTeX Kopyala': '📋 Copy BibTeX',

    // --- Documentation & PDF Center (index.html) ---
    'AKADEMİK DOKÜMANTASYON VE KILAVUZLAR': 'ACADEMIC DOCUMENTATION & GUIDES',
    '📚 Proje Kılavuzları ve Raporlar': '📚 Project Guides & Reports',
    'Güneş Dili kuramının dilbilimsel, matematiksel ve toplumsal boyutlarını inceleyen resmi rehberler.':
      'Technical guides, scholarly bibliography, interactive observatories, and downloadable A4 PDF archives.',
    'Teknik ve Akademik Rehber': 'Technical & Academic Guide',
    'Chomsky Tip-3 düzenli gramer, DFA durum geçişleri, 1.29M test hacmi ve T1-T5 matematiksel teoremlerinin akademik anlatımı.':
      'Formal exposition of the Chomsky Type-3 regular grammar, DFA transitions, 1.29M exhaustive test space, and T1 to T5 benchmarks.',
    'Raporu Oku ↗': 'Read Report ↗',
    'Akademik Gelişim Günlüğü': 'Academic Development Log',
    'Kümülatif akademik kararlar, Lean 4 teorem revizyonları, doğrulama metrikleri ve sürüm geçmişi arşivi.':
      'Cumulative architectural decisions, Lean 4 proof revisions, empirical telemetry, and version changelog.',
    'Günlüğü İncele ↗': 'Inspect Log ↗',
    'Sun-Language Theory Kütüphanesi': 'Sun-Language Theory Literature Library',
    '1694–2026 uluslararası hakemli literatür (Heyd, Lewis, Laut, Aytürk, Sampanis 2025, Sinitsyn 2026, Holder, Oflazer) ve tek tıkla BibTeX arşivi.':
      'Peer-reviewed historiography and formal literature (1664 to 2026: Heyd, Lewis, Laut, Aytürk, Sampanis 2025, Sinitsyn 2026, Holder, Oflazer) with live search and 1-click BibTeX.',
    'Etkileşimli Kütüphaneyi Aç ↗': 'Open Interactive Library ↗',
    'Logo Felsefesi ve Geometrisi': 'Logo Philosophy & Geometry',
    'Merkezî Ag kökü, radyal ışınlar, Karmaşık Kuadratik Sınır (∂ℳ) sarmalları ve 53 Holder komalık kadranın sembolik analizi.':
      'Geometric breakdown of the central Ag nucleus, radial suffix rings, Complex Quadratic Boundary (&part;&Mscr;) spirals, and 53-comma dial.',
    'Analizi Oku ↗': 'Read Analysis ↗',
    'Halka Anlatım Rehberi': 'Public Science Guide',
    "Ağır teknik terimlerden arındırılmış, Atatürk'ün vizyonunu ve Türkçe'nin matematiksel gücünü anlatan halk rehberi.":
      'Accessible introduction to agglutinative morphology, 53-TET music theory, and the historical context of the 1935 reform.',
    'Rehberi Oku ↗': 'Read Guide ↗',
    'BSL 1.1 Lisans Modeli': 'BSL 1.1 License Model',
    'Business Source License 1.1: Akademik araştırma, açık bilim ve eğitim için %100 serbest; ITouch Systems kurumsal güvenceli lisans.':
      'Business Source License 1.1: 100% free for academic, educational, and non-commercial open science; converts to Apache 2.0 on 2030-01-01.',
    'Lisansı İncele ↗': 'Review License ↗',
    'Bağımsız Web Laboratuvarı': 'Standalone Web Laboratory',
    'Tüm sözlük veri tabanı ve Karmaşık Kuadratik Sınır Dinamikleri (FNS) düzlemiyle çalışan tam teşekküllü bağımsız web laboratuvarı.':
      'Offline-capable client-side DFA laboratory with full lexicon, reverse parser, and Complex Quadratic Boundary map.',
    'Laboratuvara Giriş ↗': 'Launch Lab ↗',
    'Solar-ENSO 3D WebGL Gözlemevi': 'Solar-ENSO 3D WebGL Observatory',
    'NASA SDO AIA 193Å koronal delik + NOAA SST küresel harmonik ayna testi ve 4 perdeli 53-TET makam sonifikasyonu.':
      'Real NASA SDO AIA 193Å coronal hole and NOAA CRW SST spherical harmonic mirror test with 4-act 53-TET makam audio.',
    '3D Gözlemevini Aç ↗': 'Open 3D Observatory ↗',
    '@Renkasha × @pCwOrM: 53 Hölder Koması, φ = 37/53 Altın Oran kilidi ve 90° Hilbert stereo canlı Web Audio görselleştirici.':
      '@Renkasha × @pCwOrM: 53-Holder Comma, &phi; = 37/53 Golden Ratio lock, and 90° True Hilbert Stereo live Web Audio visualizer.',
    'Görselleştiriciyi Aç ↗': 'Open Visualizer ↗',
    'YÜKSEK ÇÖZÜNÜRLÜKLÜ A4 BASKI ARŞİVİ': 'HIGH-RESOLUTION A4 PRINT ARCHIVE',
    '📄 İndirilebilir Resmi PDF Dokümanları': '📄 Downloadable Official PDF Documents',
    'Çevrimdışı ve Yerel Okuma': 'Offline & Print-Ready',
    '6 sayfalık v2.0 önbaskı: 73 Lean 4.21.0 teoremi, 4× 300-DPI grafik, UD Türkçe BOUN+IMST değerlendirmesi ve 24 CrossRef doğrulamalı atıf.':
      '6-page v2.0 preprint: 73 Lean 4.21.0 theorems, 4 × 300-DPI figures, UD Turkish BOUN+IMST evaluation, and 24 CrossRef-audited citations.',
    'v2.0 PDF İndir 📥': 'Download v2.0 PDF 📥',
    'Zenodo v2.0 Kaydı ↗': 'Zenodo v2.0 Record ↗',
    'Güneş Dili Manifestosu': 'Sun Language Manifesto (TR)',
    'Manifesto, telemetri deneyleri ve T1-T5 kanıt defteri.': 'Turkish manifesto, exploratory telemetry, and T1 to T5 proof ledger.',
    'PDF İndir 📥': 'Download PDF 📥',
    'Logo & Amblem Felsefesi': 'Logo & Emblem Geometry (TR)',
    '53 komalık çember, Ag güneş çekirdeği ve Karmaşık Kuadratik Sınır (∂ℳ) spirali.': '53-comma circle, Ag nucleus, and Complex Quadratic Boundary (&part;&Mscr;) spiral.',
    'Chomsky Tip-3 düzenli gramer ve 53 ek ailesinin tam tablosu.': 'Chomsky Type-3 regular grammar and full 53-suffix family matrix.',
    "Atatürk'ün vizyonu, müzik-dil rezonansı ve popüler bilim dili.": 'Historical 1935 context, 53-TET music-language resonance, and popular science guide.',

    // --- Historical Founders Cards (index.html) ---
    'KURUCU DEHA VE TARİHSEL BAŞÖĞRETMEN': 'HISTORICAL ARCHIVAL MOTIF (1935)',
    '🏛️ Gazi Mustafa Kemal Atatürk (1935)': '🏛️ Mustafa Kemal Atatürk (1935 Historical Motif)',
    'Güneş-Dil Teorisinin kurucu dehası, başöğretmeni ve Türk dil devriminin ebedî mimarı.':
      'Historical architect of the 1935 Turkish language reform and the Sun-Language Theory (Güneş-Dil Teorisi).',
    'KURUCU DEHA VE BAŞÖĞRETMEN': '1935 DOLMABAHÇE HISTORICAL CONTEXT',
    '1935 Dolmabahçe Sarayı • Güneş-Dil Teorisinin Kurucusu': '1935 Dolmabahçe Palace • Historical Origin of the Radial Root Motif',
    "1935 yılında Dolmabahçe Sarayı'nda dilbilimciler ve bilim heyetleriyle birlikte Türk milletinin kadim dilinin kök hücresini ve dünya dilleriyle olan derin fonetik bağlarını ortaya koymak amacıyla Güneş-Dil Teorisini bizzat inşa etmiştir. Dildeki kök hücresini Güneş (\"Ag\") ışığı ve radyasyon felsefesiyle tanımlayarak modern dilbilime ufuk açan tarihsel kurucu vizyonun yegâne mimarıdır.":
      'In 1935, Mustafa Kemal Atatürk convened linguists in Istanbul to formulate the historical <b>Sun-Language Theory</b> (<em>Güneş-Dil Teorisi</em>), modeling words as concentric rings radiating from a central root ("Ag"). While mainstream comparative linguistics treats the 1935 monogenesis hypothesis as historically superseded (Heyd 1954; Lewis 1999; Aytürk 2009), modern <b>Sun Language v2.0</b> abstracts strictly its radial root-suffix motif as a deterministic Type-3 finite-state automaton.',
    '"Türk dili dillerin en zenginlerindendir; yeter ki bu dil şuurla işlensin." — Gazi Mustafa Kemal Atatürk':
      '"The Turkish language is among the richest of languages, provided it is cultivated with awareness." (Mustafa Kemal Atatürk, 1935)',
    'TARİHSEL ARŞİV VE DİL TASARIMI NOTLARI': '17TH-CENTURY COMPARATIVE ARCHIVE',
    '📜 17. Yüzyıl Evrensel Dil Tasarımı İncelemesi': '📜 17th-Century Universal Language Design Study',
    'Tarihsel fonetik ve yapay dil çalışmalarına dair arşivsel karşılaştırma kaydı.':
      'Archival comparison note on early modern phonetic and constructed language design.',
    '1664 TRINITY COLLEGE ARŞİVİ': '1664 TRINITY COLLEGE ARCHIVE',
    'Not Defteri İncelemesi: Of an Universall Language': 'Manuscript Note: <i>Of an Universall Language</i>',
    "1664 yılında Trinity College'daki çalışma not defterinde fonetik seslere, sesli-sessiz harf düzenlerine ve kavramsal köklere dayalı erken dönem bir sentetik dil taslağı kaleme almıştır. Bu metin, Güneş Dili'nin matematiksel kök analizleri bağlamında arşivsel bir karşılaştırma materyali olarak incelenmektedir.":
      'In 1664 at Trinity College, Cambridge, Isaac Newton drafted an early constructed-language notebook grounded in systematic phonetic roots and consonant-vowel patterns. It is preserved here strictly as a comparative historical reference alongside Sun Language morphotactics.',

    // --- WERR Open Science Corpus (index.html) ---
    'WERR-STD-2026-REV4.2 • ARALIK 2026 GÜNCEL KÜLLİYAT': 'WERR-STD-2026-REV4.2 • DECEMBER 2026 LIVE CORPUS',
    '🌐 WERR Açık Bilim Külliyatı & Lean 4 Doğrulama Ağı': '🌐 WERR Open Science Corpus & Lean 4 Verification Network',
    'Güneş Dili (Paper 11), CERN Zenodo, arXiv, Elsevier SSRN ve GitHub üzerinde çapraz doğrulanmış WERR araştırma külliyatının dilbilimsel ve 53-TET akustik ayağıdır.':
      'Sun Language (Paper 11) is the formal-language and 53-TET acoustic pillar of the WERR Open Science Corpus across CERN Zenodo, arXiv, Elsevier SSRN, and GitHub.',
    '1.642 + 1.653 = 3.295': '1,642 + 1,653 = 3,295',
    'Lean 4 Teoremi (17 Suite · 105 Dosya · 0 sorry + 4 Harici Aksiyomsız Kütüphane)': 'Lean 4 Theorems (17 Original Suites · 105 Files · 0 sorry + 4 External Axiom-Free Libraries)',
    '230 Eğri · 30× #1': '230 Curves · 30× #1',
    'NSF ICARM Eliptik Eğri Sıralaması (Rank ≥ 19 · %100 log N)': 'NSF ICARM Elliptic Curve Leaderboard (Rank &ge; 19 · 100% log N)',
    'O(1) / 24 Bayt': 'O(1) / 24 Bytes',
    'Sabit-Depolamalı Prosedürel Sentez (FNS v4.0 · ∂ℳ · Z/9Z)': 'Constant-Storage Procedural Synthesis (FNS v4.0 · &part;&Mscr; · Z/9Z)',
    'Çalışma': 'Monograph / Pillar',
    'Kapsam & Doğrulama': 'Scope & Verification',
    'Depo': 'Repository',
    'Sabit-Depolamalı (O(1) / 24-Bayt) Prosedürel Sentez (∂ℳ)': 'Constant-Storage (O(1) / 24-Byte) Procedural Synthesis (&part;&Mscr;)',
    'EVM Prosedürel Oracle v2.0 & Lean 4 Z/9Z + Page Curve (41 thm, 0 sorry)': 'EVM Procedural Oracle v2.0 & Lean 4 Z/9Z + Page Curve (41 thm, 0 sorry)',
    'Trilinear Tensor Taşıyıcı Sıkıştırma (397 thm, 0 sorry · CrocSwap #226)': 'Trilinear Tensor Carrier Compression (397 thm, 0 sorry · CrocSwap #226)',
    'Deterministik Morfoloji, 53-TET Cisim F₅₃ & Lean 4 (73 thm, 0 sorry, CI Yeşil)': 'Deterministic Morphology, 53-TET Field F₅₃ & Lean 4 (73 thm, 0 sorry, Green CI)',
    'Paper 12–16: Matematik': 'Papers 12–16: Pure Math',
    'Niemeier A8^3 · GDT v3.1.0 (82 thm) · Eliptik Elek (30× #1) · Collatz (20 thm)': 'Niemeier A8^3 · GDT v3.1.0 (82 thm) · Elliptic Sieve (30× #1) · Collatz (20 thm)',
    'Tek Tohumlu Prosedürel XOR & 16/16 Boolean İfade (29 thm, 0 sorry)': 'Single-Seed Procedural XOR & 16/16 Boolean Expressivity (29 thm, 0 sorry)',
    'Zenodo Arşivi ↗': 'Zenodo Archive ↗',
    'Biçimsel Türk Hukuku v0.5.0 (441 thm) & WerrScienceBridge (34 thm · 6 Köprü · 11 Disiplin)': 'Formal Turkish Law v0.5.0 (441 thm) & WerrScienceBridge (34 thm · 6 Bridges · 11 Disciplines)',
    'Anayasa · KVKK · TCK · TTK Deniz · 51/51 CI (0 sorry)': 'Constitution · KVKK · Penal · Maritime · 51/51 CI (0 sorry)',

    // --- Team & Footer (index.html) ---
    'YAZILIM GELİŞTİRME & ÇALIŞMA EKİBİ': 'RESEARCH & ENGINEERING TEAM',
    '⚙️ Proje Geliştirme Ekibi ve Katkıda Bulunanlar': '⚙️ Research Team & Contributors',
    "Güneş Dili'ni modern deterministik durum otomatları (DFA), Lean 4 biçimsel ispatları, morfolojik tokenizer ve web motoruyla geliştiren modern çağ çalışma grubu.":
      'The collaborative group behind Sun Language v2.0, its zero-dependency Lean 4 proof suite, deterministic morphological engine, and 53-TET acoustic studio (Tier-4 Web Affiliations).',
    'Anadolu Üniversitesi & ITouch Systems (Çukurova Üniv. Teknokent) • WERR Kurucu Mimarı · ORCID: 0009-0000-1587-8703 · ask@answerr.me': 'Anadolu University & ITouch Systems (Cukurova University Technopark) • Lead Architect · ORCID: 0009-0000-1587-8703 · ask@answerr.me',
    'Sistem ontolojisi, WERR fraktal sentezi, FNS (∂ℳ) teorem modelleri, 53 Hölder koması ses-foton fiziği ve çok disiplinli kuramsal mimarinin birleştirici omurgası.':
      'Lead researcher for Constant-Storage procedural synthesis (FNS / &part;&Mscr;), Lean 4 formal verification, 53-TET acoustic modeling, and cross-disciplinary WERR architecture.',
    'ITouch Systems (Cukurova University Technopark) • Gramer ve Deterministik Çeviri Motoru Lideri · ORCID: 0009-0002-8316-6593': 'ITouch Systems (Cukurova University Technopark) • Grammar & Deterministic Engine Lead · ORCID: 0009-0002-8316-6593',
    'Güneş Dili Gramer ve Deterministik Çeviri Motorunun ( engine/gunes_dili.py ), kök sözlüğünün ve O(N) DFA durum makinesinin kurucu geliştiricisi.':
      'Lead developer of the Sun Language deterministic grammar engine (<code>engine/gunes_dili.py</code>), canonical root lexicon, and O(N) DFA parser.',
    'Toros Üniversitesi • Morfolojik Tokenizer Mimarı · ORCID: 0009-0003-2492-8313': 'Toros University • Morphological Tokenizer Architect · ORCID: 0009-0003-2492-8313',
    "Işıma ve Rezonans Tabanlı Deterministik Morfolojik Tokenizer'ın ( tokenizer/gunes_dil_v4.py ), arşifonem kurallarının ve tekil konsonant kümesi sınır algoritmasının mimarı.":
      'Architect of the deterministic morphological tokenizer (<code>tokenizer/gunes_dil_v4.py</code>), archiphoneme rules, and exact-1 CC boundary algorithm.',
    'ITouch Systems (Cukurova University Technopark) • Kozmik İşletim Sistemi & Kuantum Mitoloji Lideri': 'ITouch Systems (Cukurova University Technopark) • Platform Engineering & Cultural Archive Lead',
    'Kozmik İşletim Sistemi ontolojisi, Kuantum Palimpsest, Yunus Emre irfanı ve dil-evren rezonansı felsefi arşivlerinin araştırmacısı ve mimarı.':
      'Platform engineering lead and curator of the comparative literary and Anatolian cultural archives.',
    'Mersin Üniversitesi • Akademik Koordinasyon ve Takım Omurgası · ORCID: 0000-0001-9490-6425': 'Mersin University • Academic Coordination & Research Governance · ORCID: 0000-0001-9490-6425',
    'Çekirdek takım omurgası, akademik koordinasyon, kurumsal strateji, dokümantasyon bütünlüğü ve araştırma yürütücülüğü.':
      'Academic coordination, documentation integrity, terminology governance, and research oversight.',
    '☀️ GÜNEŞ DİLİ EKOSİSTEMİ': '☀️ SUN LANGUAGE (GÜNEŞ DİLİ) ECOSYSTEM',
    '"Türk dili dillerin en zenginlerindendir; yeter ki bu dil şuurla işlensin." — Gazi Mustafa Kemal Atatürk, 1935':
      '"The Turkish language is among the richest of languages, provided it is cultivated with awareness." (Mustafa Kemal Atatürk, 1935)',
    '⚖️ Lisans: Business Source License 1.1 (BSL 1.1) • Açık Bilim & Akademik Araştırma Serbestisi • ITouch Systems (Cukurova University Technopark) • TÜRKPATENT TR 2026/016285 & TR 2026/016633':
      '⚖️ License: Business Source License 1.1 (BSL 1.1) • Free for Open Science & Academic Research • ITouch Systems (Cukurova University Technopark) • TURKPATENT TR 2026/016285 &amp; TR 2026/016633 • Contact: ask@answerr.me',
    '© 2026 Güneş Dili Araştırma İnisiyatifi. Tüm bilimsel, matematiksel ve manevi hakları saklıdır.':
      '© 2026 Sun Language (Güneş Dili) Open Science Initiative · WERR Collaborative Research Group.',

    // --- Sub-portal: IDE (docs/ide/index.html) ---
    'GÜNEŞ-DİL STÜDYOSU': 'SUN-LANG STUDIO',
    'GÜNEŞ-LANG STUDIO': 'SUN-LANG STUDIO',
    'v2.0 AKADEMİK ÇEVRİMİÇİ DERLEYİCİ & LAB': 'v2.0 ACADEMIC ONLINE COMPILER & LAB',
    'v2.0 AKADEMİK ÇEVRİMİÇİ LAB': 'v2.0 ACADEMIC ONLINE LAB',
    '← Ana Portala Dön': '← Back to Main Portal',
    '📖 Kütüphane (24) ↗': '📖 Library (24) ↗',
    '📚 Wiki ↗': '📚 Wiki ↗',
    '📜 Zenodo v2.0 ↗': '📜 Zenodo v2.0 ↗',
    'Örnek:': 'Example:',
    '☀️ 01 - Merhaba Dünya & Değişkenler': '☀️ 01 - Hello World & Variables',
    '🌀 02 - Özyinelemeli Fibonacci Serisi': '🌀 02 - Recursive Fibonacci Sequence',
    '🔢 03 - Asal Sayılar Eleği': '🔢 03 - Prime Number Sieve',
    '⚡ 04 - WERR 53-Hölder Rezonansı': '⚡ 04 - WERR 53-Holder Resonance',
    '📊 05 - Dinamik Dizi ve Metinler': '📊 05 - Dynamic Arrays & Strings',
    '▶ Çalıştır (Ctrl+Enter)': '<span>▶</span> Run <span style="font-size:11px; opacity:0.8;">(Ctrl+Enter)</span>',
    '🧹 Temizle': '<span>🧹</span> Clear',
    '🎵 Akustik Sentez: KAPALI': '🎵 Audio Synth: <b>OFF</b>',
    '🎵 Akustik Sentez: AÇIK': '🎵 Audio Synth: <b>ON</b>',
    '💾 İndir': '💾 Download',
    '💻 Konsol Çıktısı (Stdout)': '<span>💻</span> Console Output (Stdout)',
    '● HAZIR': '● READY',
    '🎵 WERR 53-Hölder Akustik Telemetrisi': '<span>🎵</span> WERR 53-Holder Acoustic Telemetry',
    'Toplam Adım': 'Total Steps',
    'Yürütme Süresi': 'Execution Time',
    'Aktif Koma Düğümü': 'Active Comma Nodes',
    'Baskın Frekans': 'Dominant Frequency',
    '🛡️ İstemci Tarafı Güvenlik Sandboxing: Kodunuz harici hiçbir sunucuya iletilmeden, tamamen tarayıcınızın yalıtılmış ortamında O(L) kesin deterministik FST motoruyla çalıştırılır. Sonsuz döngü ve bellek taşması koruması (150.000 adım bütçesi) devrededir. Sabit Depolama: O(1) / 24 Bayt (53 ek için 1.272 B).':
      '<b>🛡️ Client-Side Sandbox Security:</b> Your code executes entirely inside your browser sandbox via an <i>O(L)</i> deterministic FST engine without contacting any external server. Infinite-loop protection (150,000-step budget) is active. Constant Storage: <b>O(1) / 24 Bytes</b> (1,272 B total for all 53 suffixes).',
    'Gazi Mustafa Kemal Atatürk (1935) & Sir Isaac Newton (1664) Tarihsel Mirası • Lean 4.21 (73 Teorem, 0 sorry)':
      'Historical Motif: Mustafa Kemal Atatürk (1935) &amp; Isaac Newton (1664) • Lean 4.21 (73 Theorems, 0 sorry)',
    'ÇIKTI KONSOLU': 'OUTPUT CONSOLE',
    'WERR 53-HÖLDER REZONANS TELEMETRİSİ': 'WERR 53-HOLDER RESONANCE TELEMETRY',
    'KAYNAK KOD EDİTÖRÜ (.gns)': 'SOURCE CODE EDITOR (.gns)',

    // --- Sub-portal: Wiki (docs/wiki/index.html) ---
    'GÜNEŞ-DİL BİLGİ BANKASI (WIKI)': 'SUN-LANG KNOWLEDGE BASE (WIKI)',
    'GÜNEŞ-LANG BİLGİ BANKASI (WIKI)': 'SUN-LANG KNOWLEDGE BASE (WIKI)',
    '← Ana Portal': '← Main Portal',
    '💻 Studio IDE ↗': '💻 Sun-Lang Studio ↗',
    '📑 Konu Başlıkları': '📑 Contents',
    '1. Kurucu Felsefe & Miras': '1. Founding Design & Historical Motif',
    '2. Temel Sözdizim & Gramer Morfoloji': '2. Core Syntax & Grammar <span class="badge">Morphology</span>',
    '2. Temel Sözdizim & Gramer': '2. Core Syntax & Grammar',
    '3. 53 Kanonik Ek Sözlüğü Z_53': '3. 53 Canonical Suffixes <span class="badge">F_53</span>',
    '3. 53 Kanonik Ek Sözlüğü': '3. 53 Canonical Suffix Lexicon',
    '4. Derleyici & Motor Mimarisi': '4. Compiler & Engine Architecture',
    '5. Avantajlar & Güçlü Yönler': '5. Strengths & Properties',
    '6. Geleceğe ve Bilime Katkıları': '6. Scientific Applications',
    '7. Doğrulanmış Canlı Algoritmalar': '7. Verified Live Algorithms',
    '▶ Çevrimiçi Derleyicide Dene': '▶ Try in Sun-Lang Studio',
    'Güneş-Lang: Bilgi Bankası ve Başvuru Kılavuzu': 'Sun-Lang: Knowledge Base & Reference Guide',
    'Dünyanın ilk makine-ispatlı fonosemantik, nöro-akustik ve deterministik aglutinatif programlama dili ekosistemi.':
      'Machine-checked deterministic agglutinative programming language, 53-TET harmonic field, and formal grammar reference.',
    '☀️ ATATÜRK 1935 GÜNEŞ DİL TEORİSİ': '☀️ 1935 SUN-LANGUAGE THEORY MOTIF',
    '🛡️ O(1) / 24-BAYT SABİT-DEPOLAMALI': '🛡️ CONSTANT-STORAGE O(1) / 24-BYTE',
    '📐 LEAN 4.21 (73 TEOREM · 0 SORRY)': '📐 LEAN 4.21 (73 THEOREMS · 0 SORRY)',
    'Lean 4.21 Sınır Biricikliği (73 Teorem · 0 sorry)': 'Lean 4.21 Boundary Uniqueness (73 Theorems · 0 sorry)',
    'Sabit-Depolamalı O(1) / 24-Bayt Modeli': 'Constant-Storage O(1) / 24-Byte Model',
    '🏛️ 1. Kurucu Felsefe ve Tarihsel Miras': '🏛️ 1. Founding Architecture & Historical Motif',
    "Güneş-Lang; 1935 yılında Gazi Mustafa Kemal Atatürk önderliğinde Türk Dil Kurultayı'nda temelleri atılan Güneş Dil Teorisi'nin dilbilimsel sezgilerini, Sir Isaac Newton'un 1664 Cambridge el yazmalarındaki (Of an Universall Language) evrensel fonetik koordinatlarını ve 21. yüzyılın en gelişmiş matematiksel doğrulayıcısı olan Lean 4 biçimsel ispat motorunu birleştiren egemen bir programlama dilidir.":
      '<b>Sun-Lang</b> is a deterministic formal programming language combining the radial root-suffix architectural motif of the historical 1935 <em>Sun-Language Theory</em>, the comparative phonetic structure of <b>Isaac Newton</b> (1664, <em>Of an Universall Language</em>), and machine-checked <b>Lean 4.21.0</b> proofs (73 theorems, 0 sorry, zero historical monogenesis claims).',
    '⚡ 1 Ek = 1 Biçim = 1 İşlev İlkesi (Allomorfi Eliminasyonu): Geleneksel Türkçede ses uyumu kuralları gereği bir ek 4 veya 8 farklı yüzey biçimi alabilir (ör. -ler/-lar, -den/-dan/-ten/-tan). Güneş Dili bu çokbiçimliliği tek bir kanonik biçime indirger. Böylece dildeki morfolojik belirsizlik (ambiguity) matematiksel olarak 0.00 bit düzeyine çekilmiştir.':
      '<b>⚡ 1 Suffix = 1 Surface Form = 1 Function (Allomorphy Elimination):</b><br>Natural Turkish suffixes can surface in 4 to 8 harmonic variants (e.g., <i>-ler/-lar</i>, <i>-den/-dan/-ten/-tan</i>). Sun Language collapses allomorphy into one canonical CV form per grammatical function, reducing parse ambiguity to <b>0.00 bits</b>.',
    '📜 2. Temel Sözdizim (Morfo-Semantik Kökler ve Deyimler)': '📜 2. Core Syntax (Morpho-Semantic Roots & Statements)',
    "Güneş-Lang, eklemeli (aglutinatif) dillerin kök-ek mimarisini bilgisayar bilimindeki soyut sözdizim ağacı (AST) ile birebir eşler. Kod blokları Güneş'in ilk ışığını simgeleyen ag (başlangıç) kökü ile başlar.":
      'Sun-Lang maps agglutinative root-suffix morphotactics directly onto its Abstract Syntax Tree (AST). Every program begins with the canonical <code>ag</code> root block.',
    'Çekirdek Anahtar Sözcükler': 'Core Keywords',
    'Anahtar Kök': 'Keyword Root',
    'Eşdeğeri': 'Equivalent',
    'Fonotaktik Köken': 'Phonotactic Origin',
    'Görevi ve Kullanımı': 'Role & Usage',
    'Güneş / İlk Enerji': 'Sun / Entry Root',
    'Programın giriş noktası ve ana çalışma bloğu.': 'Program entry point and main execution block.',
    'Tanımlamak / Doğuş': 'Define / Declare',
    'Bellekte yeni bir değişken alanı tahsis eder: tan x yi 42 ;': 'Declares a new lexical variable binding: <code>tan x yi 42 ;</code>',
    '= (atama)': '<code>= (assign)</code>',
    'Ek-fiil / İ- kökü': 'Copula / Binding root',
    'Değişkene değer bağlar veya mevcut değeri günceller.': 'Binds or updates a variable value in the current scope.',
    'Ver- + -la (Dışa aktarım)': 'Give + emit suffix',
    'Konsola, ekrana veya akustik kanala veri basar.': 'Emits formatted output to the console and 53-TET telemetry channel.',
    'Ver- kökü': 'Return / yield root',
    'Fonksiyondan hesaplanan değeri çağırıcıya döndürür.': 'Returns a computed value from a function to its caller.',
    'Tanım / İsimlendirme': 'Definition root',
    'Yeni bir fonksiyon/yordam tanımlar: tanim topla(a, b) { ... }': 'Defines a function or procedure: <code>tanim topla(a, b) { ... }</code>',
    'if (şart)': '<code>if (cond)</code>',
    'Bak- + -ba şart eki': 'Inspect + conditional suffix',
    'Koşullu dallanma: bakba (sayi buyuk 0) { ... }': 'Conditional branch: <code>bakba (sayi buyuk 0) { ... }</code>',
    'else (olumsuz)': '<code>else</code>',
    'Bak- + -de olumsuz eki': 'Inspect + negative suffix',
    'Koşulun sağlanmadığı alternatif yürütme bloğu.': 'Fallback branch executed when the condition evaluates to false.',
    'while (döngü)': '<code>while (loop)</code>',
    'Dön- + -ke zarf-fiili': 'Turn + continuous suffix',
    'Koşul doğru olduğu sürece tekrarlanan süreç döngüsü.': 'Fuel-bounded loop repeating while the condition holds.',
    'Dur- kökü': 'Stop root',
    'Aktif döngüyü derhal sonlandırır.': 'Terminates the innermost active loop immediately.',
    'Geç- kökü': 'Skip / pass root',
    'Döngünün mevcut adımını atlayıp bir sonrakine geçer.': 'Skips the remainder of the current iteration and continues to the next.',
    'Aritmetik ve Mantık İşleçleri': 'Arithmetic & Logical Operators',
    'Sözcük İşleç': 'Word Operator',
    'Sembolik Karşılık': 'Symbolic Equivalent',
    'Türü': 'Category',
    'Örnek Kullanım': 'Example Usage',
    'Toplama / Metin Ekleme': 'Addition / String Concatenation',
    'Çıkarma / Negatiflik': 'Subtraction / Negation',
    'Çarpma (Çarp- kökü)': 'Multiplication',
    'Bölme': 'Division',
    'Modülo (Kalan Hesaplama)': 'Modulo (Remainder)',
    'Eşitlik Denetimi': 'Equality Check',
    'Eşitsizlik Denetimi': 'Inequality Check',
    'Büyüktür / Küçüktür': 'Greater Than / Less Than',
    'Büyük Eşit / Küçük Eşit': 'Greater-or-Equal / Less-or-Equal',
    'Mantıksal VE': 'Logical AND',
    'Mantıksal VEYA': 'Logical OR',
    'Mantıksal Değilleme': 'Logical NOT',
    'Yerleşik (Built-in) Kütüphane Fonksiyonları': 'Built-in Standard Library Functions',
    'Güneş-Lang çekirdeğinde harici kütüphane ihtiyacı duymadan çalışan yerleşik işlevler:': 'Zero-dependency built-in functions included in the Sun-Lang core runtime:',
    'Fonksiyon': 'Function',
    'Dönüş Türü': 'Return Type',
    'Açıklama': 'Description',
    'Sayı': 'Number',
    'Dizi': 'Array',
    'Metin': 'String',
    'Sayı (0..52)': 'Number (0..52)',
    'Dizinin eleman sayısını veya metnin karakter uzunluğunu döndürür.': 'Returns the element count of an array or character length of a string.',
    'Dizinin sonuna yeni bir eleman ekler ve diziyi günceller.': 'Appends an element to the end of an array in place.',
    'Metin veya boole değerini sayısal türe dönüştürür.': 'Converts a string or boolean value into a numeric type.',
    'Sayı veya diziyi ekrana yazdırılabilir dizgeye dönüştürür.': 'Formats a number or array as a printable string.',
    'Milisaniye cinsinden yüksek hassasiyetli zaman damgası döndürür.': 'Returns a high-resolution timestamp in milliseconds.',
    'Verilen metnin WERR 53-Hölder Koması faz indeksini hesaplar.': 'Computes the WERR 53-Holder Comma phase index (0..52) for a string.',
    '📖 3. Güneş Dili 53 Kanonik Ek Sözlüğü (Z₅₃ Harmonik Tablosu)': '📖 3. Sun Language 53 Canonical Suffixes (F₅₃ Harmonic Table)',
    'Türk Musikisindeki 53 eşit parçalı koma sistemine (53-TET) ve fraktal faz koordinatlarına (Procedural Boundary Dynamics) dayanan 53 kanonik ek ailesi. Bu ekler, allomorfi olmaksızın dildeki tüm türetme ve çekim işlevlerini temsil eder.':
      'The 53 canonical CV suffix families mapped bijectively onto the 53-TET finite field (F₅₃) and Complex Quadratic Boundary Dynamics coordinates without allomorphy.',
    'Koma (#)': 'Comma (#)',
    'Kanonik Ek': 'Canonical Suffix',
    'Frekans (Hz)': 'Frequency (Hz)',
    'Fraktal Faz Koordinatı (c = x + yi)': 'Boundary Coordinate (c = x + yi)',
    'Dilbilgisel İşlev / Yuva': 'Grammatical Function / Slot',
    '⚙️ 4. Derleyici ve Çalışma Zamanı Motorunun Teknik Özellikleri': '⚙️ 4. Compiler & Runtime Engine Architecture',
    'Güneş-Lang mimarisi, çağdaş derleyici teorisi ve matematiksel ispat bilimi ilkeleriyle inşa edilmiştir:':
      'The Sun-Lang runtime is engineered around deterministic finite-state compiler theory and machine-checked Lean 4 invariants:',
    'O(L) Doğrusal Zamanlı FST': 'O(L) Linear-Time FST',
    "Sözcük birimleme ve ayrıştırma, Sonlu Durum Dönüştürücüleri (FST) üzerinden geri izlemesiz çalışır. Metin uzunluğu L iken işlem süresi kesin olarak doğrusal O(L)'dir.":
      'Lexing and morphological splitting execute via backtracking-free Finite-State Transducers (FST) in guaranteed linear time <i>O(L)</i>.',
    '4 sıfır-bağımlılık modülde (Morphology, Holder53Field, SunLangSemantics, EcosystemBridge) toplam 73 teorem, 0 sorry ve sıfır özel aksiyom ile CI üzerinde makine onaylıdır.':
      '<b>73 machine-checked theorems</b> across 4 zero-dependency modules (<code>Morphology</code>, <code>Holder53Field</code>, <code>SunLangSemantics</code>, <code>EcosystemBridge</code>) verified with <code>0 sorry</code> and 0 custom axioms in GitHub Actions CI.',
    'Milyarlarca parametrelik ağırlık tabloları yerine ek başına 24 baytlık (53 ek için toplam 1.272 bayt) prosedürel sınır koordinatı ve deterministik sonlu durum otomatı kullanır.':
      'Uses Constant-Storage 24-byte boundary coordinates per suffix (1,272 bytes total for all 53 suffixes) and a deterministic DFA instead of dense parameter tables.',
    'WERR 53-TET Telemetrisi': 'WERR 53-TET Telemetry',
    'Yürütülen her talimat mikrotonal frekansa ve faz açısına dönüştürülür. Çalışma zamanı sadece veri üretmez; aynı zamanda fiziksel bir rezonans dalgası yayar.':
      'Each executed instruction maps to an exact 53-TET frequency and phase angle on F₅₃, providing deterministic acoustic telemetry alongside symbolic output.',
    '🛡️ 5. Dilin Avantajları ve Yapabilecekleri': '🛡️ 5. Core Advantages & Formal Guarantees',
    '1. Nöromorfik Donanım ve Beyin-Bilgisayar Arayüzleri (BCI)': '1. Neuromorphic & Exploratory Bio-Telemetry Coupling',
    '2. Sıfır Halüsinasyonlu Deterministik Mantık': '2. Zero-Ambiguity Deterministic Semantics',
    '3. Tam Turing-Complete Hesaplama Yeteneği': '3. Full Turing-Complete Expressivity',
    'Geleneksel stokastik yapay zekalarda (LLM) yaşanan "halüsinasyon" ve olasılıksal saçmalama problemi, Güneş-Lang\'in 0.00 bit entropi yapısı sayesinde kökten engellenir. Dilin grameri sadece matematiksel olarak doğrulanabilir ifadelerin çalışmasına izin verir.':
      'Every statement in Sun-Lang follows deterministic, fuel-bounded big-step operational semantics verified in Lean 4 (<code>evalExpr_deterministic</code>, <code>execStmt_deterministic</code>), eliminating syntactic ambiguity completely.',
    'Dinamik diziler, özyinelemeli fonksiyonlar, leksikal kapsam (lexical scoping), döngü denetimleri ve yerleşik fonksiyonları ile klasik dillerde (C, Python, Rust) yazılabilen tüm algoritmaları doğrudan ve zarif bir sözdizimiyle çalıştırabilir.':
      'Supports dynamic arrays, recursion, lexical scoping, control-flow loops, and built-in standard functions for full general-purpose computation.',
    '🌐 6. Bilgisayar Bilimine ve Geleceğe Ne Kazandırır?': '🌐 6. Scientific & Computational Applications',
    '💻 7. Doğrulanmış Canlı Algoritma Örnekleri': '💻 7. Verified Live Algorithms',
    'Örnek 1: Özyinelemeli Fibonacci Serisi': 'Example 1: Recursive Fibonacci Sequence',
    'Örnek 2: Asal Sayılar Eleği': 'Example 2: Prime Number Sieve',
    '💻 Güneş-Dil Stüdyosu Çevrimiçi Derleyicisinde Çalıştır ↗': '💻 Run Live in Sun-Lang Studio ↗',
    'Gazi Mustafa Kemal Atatürk (1935) & Sir Isaac Newton (1664) Bilimsel Mirası Üzerine İnşa Edilmiştir.':
      'Built on the comparative historical motifs of Mustafa Kemal Atatürk (1935) &amp; Isaac Newton (1664) with Lean 4.21 machine verification.',

    // --- Sub-portal: Lab (docs/lab/index.html) ---
    'Eklemeli · Kanıtlanabilir · Fraktal Faz Tokenlı (Procedural Boundary Tokens)':
      'Agglutinative · Verifiable · Constant-Storage 24-Byte Boundary Tokens',
    "Güneş Dili, eklemeli dillerin veriyle doğrulanmış ilkelerinden kurulan küresel bir yapay dildir. 1935 Güneş-Dil Teorisi'nin ses-anlam tablosu burada tanım gereği doğrudur: ekin ünsüzü işlev ailesini, ünlüsü aileden hangi üyenin kullanıldığını söyler. Her kelime tek bir biçimde bölünür; bunun ispatı ve testleri Kanıt defteri sekmesinde.":
      'Sun Language is a constructed, zero-ambiguity agglutinative formal language grounded in empirical morphology and machine-checked Lean 4 proofs. Each suffix consonant selects a grammatical family and its vowel selects the member; every valid word parses uniquely (see the Proof Ledger tab for exhaustive benchmarks and Lean 4 theorems).',
    'Güneş Dili Laboratuvarı ag': 'Sun Language Laboratory <span class="ag">ag</span>',
    'Çevirici': 'Translator',
    'Güneş Dili ayrıştırıcı': 'Sun Language Parser',
    'Token haritası': 'Token Map',
    'Dilbilgisi': 'Grammar',
    'Kanıt defteri': 'Proof Ledger',
    "Türkçeden Güneş Dili'ne": 'Turkish to Sun Language',
    'Çevir': 'Translate',
    'Güneş Dili': 'Sun Language',
    'Kök koyu, ekler aile rengiyle. Bir kelimeye tıklayınca fraktal yolu sağda çizilir.':
      'Root in bold, suffixes colored by family. Click any word to plot its boundary trajectory on the right.',
    'Türkçe': 'Turkish',
    'Türkçe çözümleme': 'Turkish Parse',
    'Ekler': 'Suffixes',
    'Fraktal yol': 'Boundary Orbit',
    'Sarı yıldız kök (ag = Güneş merkezde), halkalar ek sırası.':
      'Gold star marks the root (ag center); concentric rings indicate suffix slot order.',
    'Güneş Dili kelimesini çöz': 'Parse a Sun Language word',
    'Çöz': 'Parse',
    'Nasıl bölünür': 'How boundary splitting works',
    'Sözlük gerekmez: bölme yalnızca harf dizisinden yapılır. Sözlük yalnızca kökün Türkçe karşılığını göstermek için kullanılır.':
      'No lexicon required: splitting depends solely on the character sequence (exact-1 CC boundary). The lexicon is used only to display glosses.',
    'Güneş Dili token haritası': 'Sun Language Token Map',
    'Aileler': 'Families',
    'Bir noktanın üzerine gelin ya da dokunun.': 'Hover or tap any point to inspect.',
    'Ünlüler': 'Vowels',
    'Ünsüzler': 'Consonants',
    'Kök ve ek biçimi': 'Root & Suffix Shape',
    'Ek tablosu: ünsüz = aile, ünlü = üye': 'Suffix Table: Consonant = Family, Vowel = Member',
    'Ek sırası: kökten uzaklık': 'Suffix Order: Radial Distance from Root',
    'Fiil': 'Verb',
    'İsim': 'Noun',
    'Kanıtlandı': 'Proved',
    'Makine Onaylı (v2.0)': 'Machine-Checked (v2.0)',
    'Reddedildi': 'Rejected',
    'Sınanamaz': 'Untestable',
    'Kısmen': 'Partial',
    'Büyük ölçüde': 'Largely',
    'Ölçüt düzeyinde kanıtlandı': 'Metric-Verified',
    'Kısmen: 24 baytlık kod kitabı': 'Partial: 24-Byte Codebook',
    'Ölçüldü': 'Measured',
    'Lean 4.21.0 makine-onaylı çekirdek ispatları (v2.0).': 'Lean 4.21.0 machine-checked kernel proofs (v2.0).',
    '4 sıfır-bağımlılık Lean 4 modülü + GitHub Actions CI #print axioms denetimi.': '4 zero-dependency Lean 4 modules + GitHub Actions CI #print axioms audit.',
    '73 teorem (Morphology: 23, Holder53Field: 25, SunLangSemantics: 11, EcosystemBridge: 14), 0 sorry, 0 özel aksiyom · Zenodo v2.0 DOI: 10.5281/zenodo.25154049.':
      '73 theorems (Morphology: 23, Holder53Field: 25, SunLangSemantics: 11, EcosystemBridge: 14), 0 sorry, 0 custom axioms · Zenodo v2.0 DOI: 10.5281/zenodo.25154049.',
    "Güneş Dili'nde her kelime tek biçimde bölünür.": 'Every valid Sun Language word splits uniquely.',
    'Güneş Dili Türkçenin çekim yükünü taşıyabilir.': 'Sun Language carries full Turkish inflectional morphology.',
    'Güneş Dili ses envanteri evrenseldir.': 'Sun Language phoneme inventory is cross-linguistically universal.',
    'Karmaşık Kuadratik Sınır (∂ℳ) koordinatları ek işlevini taşır.': 'Complex Quadratic Boundary (∂ℳ) coordinates encode suffix families.',
    'Güneş Dili kelimeleri daha uzun mu?': 'Are Sun Language words longer than natural Turkish?',
    'Türkçe 6,45 harf · Güneş Dili 7,03 harf (+%9). Bedeli budur.': 'Natural Turkish 6.45 chars · Sun Language 7.03 chars (+9.0% length trade-off).',

    // --- Sub-portal: Academic Analysis Report (gunes_lang_akademik_analiz.html) ---
    '☀️ Ana Portal': '☀️ Main Portal',
    '💻 Güneş-Dil Stüdyosu': '💻 Sun-Lang Studio',
    '💻 Güneş-Lang Studio IDE': '💻 Sun-Lang Studio',
    '🏛️ Wiki & Sözlük': '🏛️ Wiki & Lexicon',
    '🔬 Canlı Laboratuvar': '🔬 Live Lab',
    '🖨️ PDF Olarak Kaydet / Yazdır': '🖨️ Save / Print PDF',
    'Güneş-Lang: Akademik Programlama Dili Analiz Raporu': 'Sun-Lang: Academic Programming Language Analysis Report',
    'Deterministik Morfo-Semantik Yürütme, 53-Hölder Koması Akustik Rezonansı ve Nöromorfik BCI Eşlemesi':
      'Deterministic Morpho-Semantic Execution, 53-Holder Comma Acoustic Resonance & Formal Verification',
    'Özet ve Yönetici Bildirimi': 'Abstract & Executive Summary',
    "Çağdaş yapay zeka ve hesaplama paradigmaları, stochastic subword tokenization (BPE, WordPiece) kaynaklı morfolojik parçalanma, halüsinasyon entropisi ve yüksek GPU VRAM bellek duvarı ile kısıtlanmıştır. Güneş-Lang; Gazi Mustafa Kemal Atatürk'ün 1935 Güneş Dil Teorisi sezgilerini ve Sir Isaac Newton'un 1664 Cambridge Trinity College dil notlarını, Lean 4 interaktif teorem kanıtlayıcısında aksiyomsuz (0 sorry) olarak doğrulanmış bağımlı tip teorisi ve sonlu durum otomatlarıyla birleştiren dünyanın ilk morfo-semantik ve nöro-rezonanslı programlama dilidir. Bu rapor, dilin mimari telemetrisini, benzer dillerle (Lojban, Forth, BQN, Lean 4, PyNN/Lava) teknik kıyaslamasını ve bilgisayar bilimine kazandırdığı kuramsal üstünlükleri ortaya koymaktadır.":
      'Contemporary language models face subword fragmentation on agglutinative languages, syntactic ambiguity, and dense memory bottlenecks. <strong>Sun-Lang</strong> unites a zero-ambiguity Chomsky Type-3 deterministic morphological core, <strong>73 machine-checked Lean 4.21.0 theorems (0 sorry, 0 custom axioms)</strong>, and 53-TET Holderian comma harmonic indexing (drawing strictly on the 1935 <em>Sun-Language Theory</em> radial motif and Isaac Newton\'s 1664 notebook without historical monogenesis claims). This report presents end-to-end architecture telemetry and a comparative matrix against Lojban, Forth, BQN, Lean 4, and PyNN/Lava.',
    '1. Uçtan Uca Sistem Mimarisi': '1. End-to-End System Architecture',
    'Güneş-Lang; kaynak kodun taranmasından sözdizim ağacının oluşturulmasına, değişken bağlamından 53-Hölder rezonans döngüsüne kadar tam deterministik bir boru hattı (pipeline) üzerinde çalışır:':
      'Sun-Lang executes on a fully deterministic pipeline from O(L) lexical scanning and AST construction through lexical scoping and 53-TET harmonic telemetry:',
    '2. Avantajlar ve Kısıtlar Analizi': '2. Advantages & Limitations Analysis',
    '✅ Güçlü Yönler ve Yenilikler (Advantages)': '✅ Strengths & Formal Guarantees (Advantages)',
    '⚠️ Kısıtlar ve Gelişim Alanları (Limitations)': '⚠️ Scope & Limitations',
    'Deterministik Morfotaktik (O(L)): Kök-ek sınırı tek geçişte belirlenir. Geri izleme (backtracking) ve belirsizlik sıfırdır.':
      '<strong>Deterministic Morphotactics (O(L)):</strong> The root-suffix boundary is located in a single pass with zero backtracking and zero ambiguity.',
    'Sıfır Halüsinasyon Entropisi (H = 0.00 bit): Bir biçim tam olarak bir işleve karşılık gelir; anlamsal sapma yaşanmaz.':
      '<strong>Zero Parse Ambiguity (H = 0.00 bits):</strong> One canonical surface form maps bijectively to one function with zero allomorphic drift.',
    'Sabit-Depolamalı (O(1) / 24-Bayt) Ayak İzi: Bellek duvarını aşar; ağırlık matrisleri yerine sonlu durum otomatı (DFA) ve 24 baytlık sınır koordinatları kullanır.':
      '<strong>Constant-Storage (O(1) / 24-Byte) Footprint:</strong> Replaces dense embedding tables with a deterministic DFA and 24-byte boundary coordinates (1,272 B total).',
    '53-Hölder Koması Akustik Rezonansı: Her talimat döngüsel halka Z53 üzerinde mikrotonal frekansa ve açıya (θ ∈ [0, 2π)) sahiptir.':
      '<strong>53-Holder Comma Acoustic Field (F₅₃):</strong> Every suffix maps onto the prime 53-TET finite field with sub-cent fifth accuracy (0.07c).',
    'Doğrudan Konnektom / BCI Eşlemesi: Kodlar doğrudan 158.262 nöronluk Drosophila E-PG pusula halkasına enjekte edilebilir (< 0.1 ms).':
      '<strong>Exploratory Connectome Interface:</strong> Designed for experimental multimodal encoding experiments with the WerrSoma 158K-neuron connectome simulator.',
    'Yeni Paradigma Öğrenme Eğrisi: C/Python alışkanlığı olan mühendisler için morfotaktik anahtar sözcükler (tan, yi, werla, donke) başlangıçta adaptasyon gerektirir.':
      '<strong>Learning Curve:</strong> Engineers accustomed to C or Python require brief onboarding for agglutinative keywords (<code>tan</code>, <code>yi</code>, <code>werla</code>, <code>donke</code>).',
    'Yorumlayıcı Hızı (Lab v2.0 Sürümü): Tokenizer katmanı >1.2M tok/s çalışsa da, AST yorumlayıcısı şu anda Python üzerindedir. Bir sonraki aşamada LLVM/C transpiler hedeflenmektedir.':
      '<strong>Interpreter Runtime (Lab v2.0):</strong> While the tokenizer exceeds 1.2M tok/s, the reference AST interpreter runs in Python/JS; a native C/LLVM backend is planned.',
    'Ekosistem Olgunluğu: Standart kütüphane şu an temel matematik, dizi, özyineleme ve rezonans fonksiyonlarını içerir; genişletilmiş web/GUI kütüphaneleri yapım aşamasındadır.':
      '<strong>Standard Library Scope:</strong> Currently provides core math, arrays, recursion, and 53-TET telemetry; expanded system libraries remain under development.',
    '3. Benzer Dillerle Telemetrik Karşılaştırma': '3. Comparative Telemetry Matrix',
    "Güneş-Lang'in bilgisayar bilimi tarihindeki en biçimsel, yapay ve nöromorfik dil paradigmalarıyla karşılaştırmalı telemetri matrisi aşağıdadır:":
      'Comparative architectural matrix positioning Sun-Lang alongside Lojban, Forth, BQN/APL, Lean 4, and PyNN/Lava:',
    'Kriter / Metrik': 'Criterion / Metric',
    'Güneş-Lang (WERR)': 'Sun-Lang (WERR)',
    'Temel Paradigma': 'Core Paradigm',
    'Morfo-Semantik Rezonans': 'Morpho-Semantic DFA + F₅₃',
    'Yüklem Mantığı': 'Predicate Logic',
    'Yığın (Stack)': 'Stack-Based',
    'Dizi Monoidi': 'Array Monoid',
    'Bağımlı Tip Teorisi': 'Dependent Type Theory',
    'Spiking Nöral (SNN)': 'Spiking Neural (SNN)',
    'Ayrıştırma (Parsing)': 'Parsing Complexity',
    'O(L) Deterministik FST': 'O(L) Deterministic FST',
    'O(L) Boşluk Ayrımı': 'O(L) Whitespace Split',
    'O(L) Glif Tabanlı': 'O(L) Glyph-Based',
    'O(L) Makro İnişli': 'O(L) Macro-Extensible',
    'Halüsinasyon Entropisi': 'Parse Ambiguity Entropy',
    'Spike Gürültüsü': 'Spike Stochasticity',
    'Depolama Ayak İzi': 'Storage Footprint',
    'O(1) / 24 Bayt (1.272 B)': 'O(1) / 24 Bytes (1,272 B)',
    'Akustik Rezonans (Z_53)': 'Acoustic Field (F₅₃)',
    '53-TET Hölder Koması': '53-TET Holderian Comma',
    'Yok': 'None',
    'Yok (Derleme)': 'None (Compile-time)',
    'Konnektom BCI Gecikmesi': 'Multimodal / BCI Latency',
    'Makine İspatı (Formal)': 'Formal Machine Proof',
    'Lean 4.21 (73 thm, 0 sorry)': 'Lean 4.21 (73 thm, 0 sorry)',
    'İspatlanmadı': 'Unverified',
    'Kısmi İspatlar': 'Partial Proofs',
    'Lean 4 Çekirdek': 'Lean 4 Kernel',
    '4. Doğrulanmış Çalışma Zamanı Örneği: Fibonacci & Rezonans': '4. Verified Runtime Example: Fibonacci & 53-TET Resonance',
    'Güneş-Lang motorunda çalışan ve 1.189 talimat döngüsünde bellek sızıntısı olmadan başarıyla doğrulanan özyinelemeli program örneği:':
      'Verified recursive benchmark executing in 1,189 deterministic instruction steps with zero heap leaks:',
    '5. Bu Dil Bilgisayar Bilimine ve Geleceğe Ne Kazandırır?': '5. Scientific Contribution & Future Scope'
  };

  // Exact normalized English -> Turkish translation dictionary (for EN-first sub-portals)
  const EN_TO_TR = {
    // --- Library (docs/library/index.html) ---
    '← Back to Sun Language Portal': '← Güneş Dili Ana Portalına Dön',
    'v2.0 Preprint PDF ↗': 'v2.0 Preprint PDF ↗',
    'Zenodo v2.0 (25154049) ↗': 'Zenodo v2.0 (25154049) ↗',
    'Full references.bib ↗': 'Tam references.bib ↗',
    'README (EN) ↗': 'README (EN) ↗',
    'Sun-Language Theory & 53-TET Academic Library': 'Güneş-Dil Teorisi & 53-TET Akademik Kaynak Kütüphanesi',
    'Verified scholarly bibliography (1694 to 2026) spanning historical Sun-Language Theory ( Güneş-Dil Teorisi ), 53-TET Holderian comma acoustics, Turkish computational morphology, and Lean 4 formal verification.':
      'Tarihsel <strong>Güneş-Dil Teorisi</strong> (<em>Sun-Language Theory</em>), 53-TET Hölder koması akustiği, Türkçe hesaplamalı morfoloji ve Lean 4 biçimsel doğrulama alanlarında doğrulanmış bilimsel kaynakça (1664–2026).',
    'WERR-STD-2026-REV4.2 Bilingual & Epistemological Standard: In English computer science texts we use Sun Language (short: Sun-Lang ) for our deterministic formal-language engine, and hyphenated Sun-Language Theory for the 1935 historical linguistic framework. Modern Sun Language v2.0 makes zero historical monogenesis claims; all parse uniqueness claims are strictly machine-checked in Lean 4.21.0 ( 73 theorems, 0 sorry, 0 custom axioms ).':
      '<strong>WERR-STD-2026-REV4.2 İki Dilli &amp; Epistemolojik Standart:</strong> İngilizce bilgisayar bilimleri metinlerinde deterministik biçimsel dil motorumuz için <strong>Sun Language</strong> (kısa: <strong>Sun-Lang</strong>), 1935 tarihsel dilbilim çerçevesi için tireli <strong>Sun-Language Theory</strong> (<em>Güneş-Dil Teorisi</em>) kullanılır. Modern Güneş Dili v2.0 tarihsel köken/monogenez iddiası taşımaz; tüm ayrıştırma biricikliği iddiaları Lean 4.21.0 çekirdeğinde makine onaylıdır (<strong>73 teorem, 0 sorry, 0 özel aksiyom</strong>).',

    // --- Renkasha Visualizer (docs/renkasha_visualizer/index.html) ---
    '☀️ GÜNEŞ DİLİ × 53-TET RIEMANN ZETA SONIFICATION': '☀️ GÜNEŞ DİLİ × 53-TET RİEMANN ZETA SONİFİKASYONU',
    '▶ Play & Visualize': '▶ Oynat & Görselleştir',
    '8 PRIME HARMONIC RESONATORS (Z₅₃)': '8 ASAL HARMONİK REZONATÖR (F₅₃)',
    'RIEMANN ZERO & 53-HÖLDER TELEMETRY': 'RİEMANN SIFIRLARI & 53-HÖLDER TELEMETRİSİ',
    'Scale: f = 110 · 2^(k/53) Hz': '<strong>Ölçek:</strong> f = 110 · 2^(k/53) Hz',
    'Zeros: γ₁=14.1347, γ₂=21.0220, γ₃=25.0109': '<strong>Sıfırlar:</strong> &gamma;₁=14.1347, &gamma;₂=21.0220, &gamma;₃=25.0109',
    'Revision: Two-zero beat Hilbert envelope (min 0.00 → max 1.00)': '<strong>Revizyon:</strong> İki-sıfırlı vuruş Hilbert zarfı (min 0.00 → maks 1.00)',
    'Open Science Advances Humanity Together': 'Açık Bilim İnsanlığı Birlikte İleri Taşır',

    // --- Solar-ENSO Mirror Observatory (docs/solar_enso_mirror/index.html) ---
    '☀️ GÜNEŞ DİLİ × WERR · CORONAL HOLE ↔ EL NIÑO (ENSO) MIRROR OBSERVATORY': '☀️ GÜNEŞ DİLİ × WERR · KORONAL DELİK ↔ EL NİÑO (ENSO) AYNA GÖZLEMEVİ',
    '1. LIVE SATELLITE SNAPSHOT (DEC 2–3, 2026)': '1. CANLI UYDU ANLIK GÖRÜNTÜSÜ (2–3 ARALIK 2026)',
    'Super El Niño crimson tongue (+4.5 °C) faces trans-equatorial southern coronal hole CH 15 (-4 polarity).':
      'Süper El Niño sıcak dili (+4.5 °C), ekvator-aşırı güney koronal deliği CH 15 (-4 kutupluluk) ile karşı karşıya.',
    '2. SPHERICAL HARMONIC Y_ℓᵐ MIRROR TEST (ℓ=1..8)': '2. KÜRESEL HARMONİK Y_ℓᵐ AYNA TESTİ (ℓ=1..8)',
    'Shared low-ℓ equatorial geometry aligns on N–S reflection; full antipodal parity (+0.087) rejects a literal 1:1 mirror.':
      'Ortak düşük-ℓ ekvatoral geometri K–G yansımasında hizalanır; tam antipodal parite (+0.087) birebir 1:1 ayna savını eler.',
    '3. 76-YEAR HALE TERMINATORS (1950–2026 · N=921m)': '3. 76 YILLIK HALE SONLANDIRICILARI (1950–2026 · N=921 ay)',
    'Not locked month-to-month, yet 6 of 6 Hale solar terminators coincide with rapid El Niño → La Niña drops (up to −3.88 °C).':
      'Aydan aya kilitli değil; ancak 6/6 Hale güneş sonlandırıcısının tamamı hızlı El Niño → La Niña düşüşleriyle (−3.88 °C\'ye dek) örtüşür.',
    '▶ Play 32s 53-TET Stereo': '▶ 32 sn 53-TET Stereo Oynat',
    '🪞 Toggle N–S Mirror Flip': '🪞 K–G Ayna Çevirmesini Aç/Kapat',
    'Y_ℓᵐ Deform:': 'Y_ℓᵐ Deformasyon:'
  };

  // Normalize keys once for O(1) lookup
  const TR_MAP = new Map();
  Object.entries(TR_TO_EN).forEach(([k, v]) => TR_MAP.set(norm(k), v));
  const EN_MAP = new Map();
  Object.entries(EN_TO_TR).forEach(([k, v]) => EN_MAP.set(norm(k), v));

  // Explicit key-based UI translations for dynamic widgets
  const KEYS = {
    'sim.placeholder.tr2gd': { tr: 'Kelime girin...', en: 'Type a Turkish word...' },
    'sim.placeholder.gd2tr': { tr: 'Güneş Dili kelimesi girin...', en: 'Type a Sun Language word...' },
    'sim.input.tr2gd': { tr: 'Türkçe Kelime Girişi', en: 'Turkish Word Input' },
    'sim.input.gd2tr': { tr: 'Güneş Dili Kelime Girişi (DFA)', en: 'Sun Language Input (DFA)' },
    'sim.output.tr2gd': { tr: 'Güneş Dili Çıktısı (Kanonik Biçim)', en: 'Sun Language Output (Canonical Form)' },
    'sim.output.gd2tr': { tr: 'DFA Morfolojik Çözümleme Sonucu', en: 'DFA Morphological Parse Result' },
    'btn.copied': { tr: '✓ Kopyalandı!', en: '✓ Copied!' },
    'lib.search': {
      tr: '24 doğrulanmış kaynakta yazar, başlık, yıl veya DOI ara (ör. Aytürk, Holder, Lean 4, BOUN, 25154049)...',
      en: 'Search 24 verified references by author, title, year, or DOI (e.g., Aytürk, Holder, Lean 4, BOUN, 25154049)...'
    },
    'lib.cat.all': { tr: 'Tümü', en: 'All' },
    'lib.cat.primary': { tr: 'Birincil 1664-1937', en: 'Primary 1664-1937' },
    'lib.cat.intl': { tr: 'Uluslararası Çalışmalar', en: 'International Studies' },
    'lib.cat.turkish': { tr: 'Türk Filolojisi', en: 'Turkish Philology' },
    'lib.cat.acoustics': { tr: '53-TET & Makam', en: '53-TET & Makam' },
    'lib.cat.formal': { tr: 'Biçimsel, UD & Lean 4', en: 'Formal, UD & Lean 4' },
    'lib.tag.primary': { tr: 'BİRİNCİL 1664-1937', en: 'PRIMARY 1664-1937' },
    'lib.tag.intl': { tr: 'ULUSLARARASI', en: 'INTERNATIONAL' },
    'lib.tag.turkish': { tr: 'TÜRK FİLOLOJİSİ', en: 'TURKISH PHILOLOGY' },
    'lib.tag.acoustics': { tr: '53-TET & MAKAM', en: '53-TET & MAKAM' },
    'lib.tag.formal': { tr: 'BİÇİMSEL, UD & LEAN 4', en: 'FORMAL, UD & LEAN 4' },
    'lib.copy': { tr: 'BibTeX Kopyala', en: 'Copy BibTeX' },
    'lib.copied': { tr: 'Kopyalandı!', en: 'Copied!' },
    'lib.source': { tr: 'DOI / Kaynak ↗', en: 'DOI / Source ↗' },
    'wiki.search': {
      tr: "🔍 Ek, işlev veya koma numarasına göre ara (ör. 'la', 'zaman', 'çatı')...",
      en: "🔍 Search by suffix, grammatical function, or comma # (e.g., 'la', 'tense', 'case')..."
    },
    'lib.empty': { tr: 'Eşleşen kaynak bulunamadı:', en: 'No matching references found for' }
  };

  let currentLang = detectInitialLang();
  const pageDefault = detectPageDefault();

  function detectPageKey() {
    const dp = (document.body && document.body.dataset && document.body.dataset.page) || '';
    if (dp) return dp;
    const path = window.location.pathname.toLowerCase();
    if (path.includes('/library')) return 'library';
    if (path.includes('/ide')) return 'ide';
    if (path.includes('/wiki')) return 'wiki';
    if (path.includes('/lab')) return 'lab';
    if (path.includes('akademik_analiz')) return 'paper';
    if (path.includes('renkasha')) return 'renkasha';
    if (path.includes('solar_enso')) return 'solar_enso';
    return 'home';
  }

  function injectStyles() {
    if (document.getElementById('sl-i18n-style')) return;
    const st = document.createElement('style');
    st.id = 'sl-i18n-style';
    st.textContent = `
      .sl-lang-switch {
        display: inline-flex;
        align-items: center;
        background: rgba(10, 15, 28, 0.85);
        border: 1px solid rgba(255, 215, 0, 0.35);
        border-radius: 999px;
        padding: 2px;
        gap: 2px;
        font-family: 'IBM Plex Mono', ui-monospace, monospace;
        font-size: 11.5px;
        line-height: 1;
        vertical-align: middle;
        flex-shrink: 0;
      }
      .sl-lang-btn {
        border: none;
        background: transparent;
        color: #94a3b8;
        padding: 5px 9px;
        border-radius: 999px;
        cursor: pointer;
        font-family: inherit;
        font-size: inherit;
        font-weight: 700;
        letter-spacing: 0.4px;
        transition: all 0.15s ease;
      }
      .sl-lang-btn:hover { color: #fff; }
      .sl-lang-btn.active {
        background: linear-gradient(135deg, #ffd700, #f59e0b);
        color: #05070b;
        box-shadow: 0 0 12px rgba(255, 215, 0, 0.35);
      }
      .sl-lang-floating {
        position: fixed;
        top: 12px;
        right: 14px;
        z-index: 9500;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.55);
      }
    `;
    document.head.appendChild(st);
  }

  function createSwitcher(extraClass) {
    const wrap = document.createElement('div');
    wrap.className = 'sl-lang-switch' + (extraClass ? ' ' + extraClass : '');
    wrap.setAttribute('role', 'group');
    wrap.setAttribute('aria-label', 'Language / Dil');
    ['tr', 'en'].forEach((code) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'sl-lang-btn' + (currentLang === code ? ' active' : '');
      btn.dataset.slLang = code;
      btn.textContent = code.toUpperCase();
      btn.setAttribute('aria-pressed', currentLang === code ? 'true' : 'false');
      btn.addEventListener('click', () => setLang(code));
      wrap.appendChild(btn);
    });
    return wrap;
  }

  function mountSwitchers() {
    injectStyles();
    const mounts = document.querySelectorAll('[data-sl-lang-mount]');
    if (mounts.length > 0) {
      mounts.forEach((m) => {
        if (m.querySelector('.sl-lang-switch')) return;
        m.appendChild(createSwitcher());
      });
      return;
    }
    // Smart auto-mount into existing portal nav/header containers
    const target =
      document.querySelector('.nav-actions') ||
      document.querySelector('.nav-links-right') ||
      document.querySelector('header .nav-links') ||
      document.querySelector('.topbar') ||
      document.querySelector('.top-actions');
    if (target) {
      target.prepend(createSwitcher());
    } else {
      document.body.appendChild(createSwitcher('sl-lang-floating'));
    }
  }

  const SELECTOR = 'h1, h2, h3, h4, p, a, button, span, label, th, td, figcaption, div, li, option';
  const BLOCK_CHILD_SEL = 'h1, h2, h3, h4, p, div, table, figure, section, ul, ol';

  function shouldSkip(el) {
    if (!el || el.closest('.sl-lang-switch, pre, svg, script, style, .sample-chips, #codeInput, #highlightArea')) return true;
    if (el.id === 'gdOutput' || el.id === 'v2BibtexBlock') return true;
    return false;
  }

  function applyDomTranslations(lang) {
    const map = pageDefault === 'tr' ? TR_MAP : EN_MAP;
    const translatingAway = lang !== pageDefault;

    // 1. Explicit data-i18n attributes
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const k = el.getAttribute('data-i18n');
      if (KEYS[k] && KEYS[k][lang] != null) el.textContent = KEYS[k][lang];
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      const k = el.getAttribute('data-i18n-placeholder');
      if (KEYS[k] && KEYS[k][lang] != null) el.placeholder = KEYS[k][lang];
    });

    // 2. Normalized leaf/block dictionary pass (100% lossless via __slOrigHTML cache)
    const nodes = document.querySelectorAll(SELECTOR);
    for (const el of nodes) {
      if (shouldSkip(el)) continue;
      if (el.tagName === 'DIV' && el.querySelector(BLOCK_CHILD_SEL + ', a, button, input, canvas, iframe')) continue;
      if (el.tagName === 'A' && el.querySelector('h1, h2, h3, h4, p, div')) continue;

      if (el.__slOrigKey === undefined) {
        const key = norm(el.textContent);
        if (map.has(key)) {
          el.__slOrigKey = key;
          el.__slOrigHTML = el.innerHTML;
        } else {
          el.__slOrigKey = null;
        }
      }
      if (el.__slOrigKey) {
        if (translatingAway) {
          el.innerHTML = map.get(el.__slOrigKey);
        } else {
          el.innerHTML = el.__slOrigHTML;
        }
      }
    }

    // 3. Special EN-first visualizers title upgrade (WERR-STD-2026-REV4.2: Sun Language in EN)
    const pk = detectPageKey();
    if (pk === 'renkasha' || pk === 'solar_enso') {
      const h1 = document.querySelector('h1');
      if (h1) {
        if (h1.__slInit === undefined) h1.__slInit = h1.innerHTML;
        if (lang === 'en') {
          h1.innerHTML = h1.__slInit.replace(/GÜNEŞ DİLİ/g, 'SUN LANGUAGE (GÜNEŞ DİLİ)');
        }
      }
    }

    // 4. Keep embedded lab iframe synced with chosen locale
    const labFrame = document.getElementById('labIframe');
    if (labFrame) {
      const want = `lab/index.html?lang=${lang}`;
      if (labFrame.getAttribute('src') !== want) {
        labFrame.setAttribute('src', want);
      }
    }

    // 5. Update document title and <html lang>
    document.documentElement.lang = lang;
    if (PAGE_TITLES[pk] && PAGE_TITLES[pk][lang]) {
      document.title = PAGE_TITLES[pk][lang];
    }

    // 6. Update active button states
    document.querySelectorAll('.sl-lang-btn').forEach((btn) => {
      const active = btn.dataset.slLang === lang;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
  }

  function setLang(lang, opts = {}) {
    if (lang !== 'tr' && lang !== 'en') return;
    currentLang = lang;
    try {
      localStorage.setItem(STORAGE_KEY, lang);
      if (!opts.skipUrl) {
        const u = new URL(window.location.href);
        u.searchParams.set('lang', lang);
        window.history.replaceState({}, '', u.toString());
      }
    } catch (_) {}
    applyDomTranslations(lang);
    window.dispatchEvent(new CustomEvent('sunlang:langchange', { detail: { lang } }));
  }

  function t(key, fallback) {
    if (KEYS[key] && KEYS[key][currentLang] != null) return KEYS[key][currentLang];
    return fallback || key;
  }

  window.SunLangI18n = {
    getLang: () => currentLang,
    setLang,
    t,
    refresh: () => applyDomTranslations(currentLang)
  };

  function boot() {
    mountSwitchers();
    applyDomTranslations(currentLang);
    // Re-notify listeners after initial mount
    window.dispatchEvent(new CustomEvent('sunlang:langchange', { detail: { lang: currentLang } }));
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
