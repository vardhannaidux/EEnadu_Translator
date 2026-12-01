# -*- coding: utf-8 -*-
"""
Regression tests against the 4C Lipika phonetic keymap (reference/Telugu4CEnglishPhonetic.ini).

The keymap is the font vendor's own keyboard driver: each entry maps a key sequence to
backspaces (byte 8) plus the glyph bytes to emit. Simulating typing a phonetic spelling
gives the vendor's rendering of that syllable, which the engine must reproduce.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from translation_engine import translate_text, run_selftest  # noqa: E402
from linguistic_utils import robust_encode  # noqa: E402
from keymap import type_keys  # noqa: E402


# (Telugu, phonetic keys) pairs whose engine output must equal the keymap's.
KEYMAP_CASES = [
    # ఘ / ఝ / భ with vowel signs
    ("ఘీ", "ghee"), ("ఘు", "ghu"), ("ఘె", "ghe"), ("ఘో", "ghO"), ("ఘౌ", "ghau"),
    ("ఝా", "jhA"), ("ఝి", "jhi"), ("ఝు", "jhu"), ("ఝే", "jhE"), ("ఝొ", "jho"),
    ("భా", "bhA"), ("భీ", "bhee"), ("భె", "bhe"), ("భే", "bhE"), ("భో", "bhO"), ("భౌ", "bhau"),
    ("యొ", "yo"),
    # clusters
    ("కర్మ", "karma"), ("ధర్మం", "dharmaM"), ("లజ్జ", "lajja"), ("ఉజ్జయిని", "ujjayini"),
    ("ఆశ్చర్యం", "AScaryaM"), ("శ్లోకం", "SlOkaM"), ("ఝాన్సీ", "jhAnsee"), ("భేటీ", "bhETee"),
    ("ధ్యా", "dhyA"), ("ర్చా", "rcA"), ("ద్ధి", "ddhi"), ("ద్వి", "dvi"), ("జి", "ji"),
    ("డ్డూ", "DDoo"), ("డ్డి", "DDi"), ("ళ్యా", "LyA"), ("ర్రె", "rre"), ("వెళ్లే", "veLlE"),
    ("ప్లా", "plA"), ("స్సా", "ssA"), ("స్వా", "svA"), ("స్వ", "sva"), ("స్వీ", "svee"),
    ("స్తీ", "stee"), ("స్నీ", "snee"), ("స్పీ", "spee"), ("ప్లీ", "plee"), ("ట్రాఫిక్", "TrAfik"),
    # vattus: ఠ, హ, aspirates (ఫ ఢ భ ఖ ఝ), క
    ("నిష్ఠ", "nishTha"), ("అర్హత", "arhata"), ("క్ఫ", "kfa"), ("క్ఢ", "kDha"), ("ద్భ", "dbha"),
    ("క్ఖ", "kkha"), ("క్ఝ", "kjha"), ("క్కి", "kki"), ("క్కే", "kkE"), ("క్కె", "kke"),
    ("అక్కడి", "akkaDi"), ("హక్కు", "hakku"), ("ఎక్కే", "ekkE"),
    # vowel signs over a vattu
    ("స్టో", "sTO"), ("స్తో", "stO"), ("స్పొ", "spo"), ("పోస్టు", "pOsTu"), ("ర్షి", "rshi"),
    ("ధ్కా", "dhkA"), ("ధ్వి", "dhvi"), ("ద్ధీ", "ddhee"), ("చ్రి", "cri"), ("చ్రీ", "cree"),
    ("ప్రో", "prO"), ("య్యే", "yyE"), ("యూ", "yoo"), ("చేసుకోవాలి", "cEsukOvAli"),
    # halant (pollu) forms
    ("ఘ్", "gh"), ("ఛ్", "C"), ("ఝ్", "jh"), ("ఢ్", "Dh"), ("థ్", "th"), ("ధ్", "dh"),
    ("భ్", "bh"), ("మ్", "m"), ("య్", "y"), ("వ్", "v"), ("శ్", "S"), ("ష్", "sh"), ("హ్", "h"),
]


@pytest.mark.parametrize("telugu,keys", KEYMAP_CASES)
def test_matches_4c_keymap(telugu, keys):
    assert list(robust_encode(translate_text(telugu))) == type_keys(keys)


def test_ground_truth_selftest():
    passed, total, report = run_selftest()
    assert passed == total, report
