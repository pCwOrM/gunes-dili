"""
Comprehensive verification tests for Sun Language (Gunes Dili) v2.0:
  - Tokenizer (`tokenizer/gunes_dil_v4.py`) deterministic morphology
  - Translation engine (`engine/gunes_dili.py`) Turkish -> Sun Language mapping
  - 53-TET (53-Holder Comma) mathematical & Makam tuning invariants
  - Sun-Lang (`.gns`) example program execution
"""

import math
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tokenizer"))
sys.path.insert(0, str(ROOT / "engine"))

import gunes_dil_v4 as M  # noqa: E402
import gunes_dili as G  # noqa: E402


@pytest.mark.parametrize(
    "word",
    [
        "kitaplarımızdan",
        "gidiyorlardı",
        "evlerimizdeki",
        "güneşten",
        "öğretmenlerimiz",
        "anlayamadıklarımız",
    ],
)
def test_tokenizer_accepts_turkish_agglutination(word: str):
    res = M.tokenize(word)
    assert res["durum"] == "KABUL", f"Expected KABUL for {word}, got {res}"
    assert len(res["tokenlar"]) >= 2


def test_tokenizer_determinism():
    w = "kitaplarımızdan"
    r1 = M.tokenize(w)
    r2 = M.tokenize(w)
    assert r1["durum"] == r2["durum"]
    assert [p for p, _ in r1["tokenlar"]] == [p for p, _ in r2["tokenlar"]]


def test_turkish_to_sun_language_translation():
    tok = M.tokenize("gidiyorlardı")
    gd = G.turkceden(tok, M)
    assert isinstance(gd, dict)
    assert "kelime" in gd and len(gd["kelime"]) > 0


def test_holder_53_field_and_tuning_accuracy():
    # 53 is prime; pure fifth 31/53, major third 17/53, golden ratio 37/53
    assert math.gcd(31, 53) == 1
    assert math.gcd(17, 53) == 1
    assert math.gcd(37, 53) == 1
    assert (31 * 12) % 53 == 1
    assert (37 * 43) % 53 == 1
    assert (17 * 25) % 53 == 1

    # Pure fifth error < 0.1 cents
    fifth_cents = 1200.0 * (31.0 / 53.0)
    just_fifth_cents = 1200.0 * math.log2(1.5)
    assert abs(fifth_cents - just_fifth_cents) < 0.1

    # Pure major third error < 1.5 cents (vs 13.7 cents in 12-TET)
    third_cents = 1200.0 * (17.0 / 53.0)
    just_third_cents = 1200.0 * math.log2(1.25)
    assert abs(third_cents - just_third_cents) < 1.5

    # Golden Ratio lock error < 5.0 cents
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    phi_cents = 1200.0 * (37.0 / 53.0)
    exact_phi_cents = 1200.0 * math.log2(phi)
    assert abs(phi_cents - exact_phi_cents) < 5.0


@pytest.mark.parametrize(
    "scale",
    [
        [0, 9, 17, 22, 31, 40, 48, 53],   # Rast
        [0, 5, 17, 22, 31, 36, 48, 53],   # Hicaz
        [0, 8, 17, 22, 31, 41, 48, 53],   # Huseyni
        [0, 8, 13, 25, 31, 39, 44, 53],   # Huzzam
    ],
)
def test_makam_scale_invariants(scale):
    assert scale[0] == 0
    assert scale[-1] == 53
    assert 31 in scale
    assert all(a < b for a, b in zip(scale, scale[1:]))


@pytest.mark.parametrize(
    "example_name",
    [
        "01_merhaba.gns",
        "02_fibonacci.gns",
        "03_asal_sayilar.gns",
        "04_werr_rezonans.gns",
    ],
)
def test_sun_lang_examples_execute_cleanly(example_name: str):
    ex_path = ROOT / "gunes_lang" / "examples" / example_name
    assert ex_path.is_file()
    proc = subprocess.run(
        [sys.executable, "-m", "gunes_lang", str(ex_path)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert proc.returncode == 0, f"{example_name} failed:\n{proc.stdout}\n{proc.stderr}"
