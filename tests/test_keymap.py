# -*- coding: utf-8 -*-
"""
Regression tests against the 4C Lipika phonetic keymap (reference/Telugu4CEnglishPhonetic.ini).

The keymap is the font vendor's own keyboard driver: each entry maps a key sequence to
backspaces (byte 8) plus the glyph bytes to emit. Simulating typing a phonetic spelling
gives the vendor's rendering of that syllable, which the engine must reproduce.
"""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from translation_engine import translate_text, run_selftest  # noqa: E402
from linguistic_utils import robust_encode  # noqa: E402

KEYMAP = Path(__file__).resolve().parents[1] / "reference" / "Telugu4CEnglishPhonetic.ini"


def _load_keymap():
    table = {}
    for line in KEYMAP.read_text(encoding="latin-1").splitlines():
        parts = line.strip().split("=")
        if len(parts) != 3 or line.startswith("'") or parts[1] in table:
            continue  # the driver uses the first definition of a key sequence
        try:
            table[parts[1]] = [int(x) for x in parts[2].split(",") if x.strip()]
        except ValueError:
            pass
    return table


_TABLE = _load_keymap()


def type_keys(keys):
    """Bytes the 4C Lipika driver produces for a typed key sequence."""
    buf, hist = [], []
    for ch in keys:
        hist.append(str(ord(ch)))
        for n in range(min(8, len(hist)), 0, -1):
            out = _TABLE.get("".join(hist[-n:]))
            if out is not None:
                for b in out:
                    if b == 8:
                        if buf:
                            buf.pop()
                    else:
                        buf.append(b)
                break
        else:
            buf.append(ord(ch))
    return buf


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
