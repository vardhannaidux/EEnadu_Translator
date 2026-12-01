# -*- coding: utf-8 -*-
"""
keymap.py — Simulator for the 4C Lipika phonetic keyboard driver.

reference/Telugu4CEnglishPhonetic.ini is the font vendor's keymap: each entry maps
a typed key sequence to backspaces (byte 8) plus glyph bytes to emit. Simulating
typing gives the vendor's own byte sequence for a syllable, which is used to
verify the engine (tests/test_keymap.py) and to decode text typed with the driver
(translation_engine's legacy -> Unicode table).
"""
from functools import lru_cache
from pathlib import Path

KEYMAP_PATH = Path(__file__).resolve().parent / "reference" / "Telugu4CEnglishPhonetic.ini"

# Phonetic key for each consonant and vowel sign in this keymap.
CONSONANT_KEYS = {
    'క': 'k', 'ఖ': 'kh', 'గ': 'g', 'ఘ': 'gh', 'చ': 'c', 'ఛ': 'C', 'జ': 'j', 'ఝ': 'jh',
    'ట': 'T', 'ఠ': 'Th', 'డ': 'D', 'ఢ': 'Dh', 'ణ': 'N', 'త': 't', 'థ': 'th', 'ద': 'd',
    'ధ': 'dh', 'న': 'n', 'ప': 'p', 'ఫ': 'f', 'బ': 'b', 'భ': 'bh', 'మ': 'm', 'య': 'y',
    'ర': 'r', 'ల': 'l', 'ళ': 'L', 'వ': 'v', 'శ': 'S', 'ష': 'sh', 'స': 's', 'హ': 'h',
}
# Clusters with their own key in this keymap.
CLUSTER_KEYS = {'క్ష': 'x', 'జ్ఞ': 'J'}
VOWEL_SIGN_KEYS = {
    None: 'a', 'ా': 'A', 'ి': 'i', 'ీ': 'ee', 'ు': 'u', 'ూ': 'oo', 'ె': 'e', 'ే': 'E',
    'ై': 'ai', 'ొ': 'o', 'ో': 'O', 'ౌ': 'au', 'ృ': 'RU',
}


@lru_cache(maxsize=1)
def _table():
    table = {}
    if not KEYMAP_PATH.exists():
        return table
    for line in KEYMAP_PATH.read_text(encoding="latin-1").splitlines():
        parts = line.strip().split("=")
        if len(parts) != 3 or line.startswith("'") or parts[1] in table:
            continue  # the driver uses the first definition of a key sequence
        try:
            table[parts[1]] = [int(x) for x in parts[2].split(",") if x.strip()]
        except ValueError:
            pass
    return table


def available():
    return bool(_table())


def type_keys(keys):
    """Bytes the 4C Lipika driver produces for a typed key sequence."""
    table = _table()
    buf, hist = [], []
    for ch in keys:
        hist.append(str(ord(ch)))
        for n in range(min(8, len(hist)), 0, -1):
            out = table.get("".join(hist[-n:]))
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
