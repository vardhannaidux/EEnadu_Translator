# -*- coding: utf-8 -*-
"""
linguistic_utils.py — Unified Telugu Parser and Linguistic Utilities.
Telugu Unicode syllable segmentation and legacy (CP1252) byte encoding.
"""

import sys
import re
from typing import List, Dict, Tuple, Optional, Any
from translation_mappings import (
    CONSONANTS, MATRAS, HALANT, ANUSVARA, VISARGA,
    PRE_BASE_SUBS, POST_BASE_SUBS, VOWELS, RA
)
from config import setup_logger

# Initialize logger
logger = setup_logger("linguistic_utils")

# =====================================================================
# 1. Telugu Unicode Syllable Segmenter (from parser.py)
# =====================================================================

def _is_consonant(ch: str) -> bool:
    """Checks if a character is a Telugu consonant."""
    return ch in CONSONANTS

def _is_matra(ch: str) -> bool:
    """Checks if a character is a Telugu matra."""
    return ch in MATRAS

def _is_vowel(ch: str) -> bool:
    """Checks if a character is an independent Telugu vowel."""
    return ch in VOWELS

def _is_telugu(ch: str) -> bool:
    """Checks if a character is in the Telugu Unicode range."""
    return 0x0C00 <= ord(ch) <= 0x0C7F


def segmentize(text: str) -> List[Dict[str, Any]]:
    """
    Segments a Telugu Unicode string into a list of syllable dictionaries.
    
    Args:
        text (str): Modern Telugu Unicode string.
        
    Returns:
        List[Dict[str, Any]]: A list of parsed syllable dictionaries.
    """
    logger.debug(f"Starting syllable segmentation for text of length: {len(text)}")
    chars = list(text)
    n = len(chars)
    i = 0
    result = []

    while i < n:
        ch = chars[i]

        # Passthrough non-Telugu characters
        if not _is_telugu(ch):
            result.append({'literal': ch})
            i += 1
            continue

        # Independent vowel
        if _is_vowel(ch):
            raw = ch
            i += 1
            post_mods = []
            while i < n and chars[i] in (ANUSVARA, VISARGA):
                post_mods.append(chars[i])
                raw += chars[i]
                i += 1
            result.append({
                'vowel': ch,
                'post_mods': post_mods,
                'raw': raw,
            })
            continue

        # Non-consonant Telugu (orphan halant/anusvara/visarga/matra)
        if not _is_consonant(ch):
            # Orphan matras: engine handles via 'literal' -> ord()
            result.append({'literal': ch})
            i += 1
            continue

        # Collect consonant cluster (C1 + halant + C2 + ...)
        raw = ch
        cluster = [ch]
        i += 1
        while i < n and chars[i] == HALANT:
            raw += chars[i]
            i += 1
            if i < n and _is_consonant(chars[i]):
                raw += chars[i]
                cluster.append(chars[i])
                i += 1

        # Classify cluster into base / pre_subs / post_subs
        pre_subs = []
        post_subs = []

        if len(cluster) == 1:
            base = cluster[0]
        else:
            # RA as first consonant IS a pre-base (reph).
            first_is_other_pre = (
                cluster[0] in PRE_BASE_SUBS
                and cluster[-1] not in POST_BASE_SUBS
            )

            if first_is_other_pre:
                base = cluster[-1]
                for c in cluster[:-1]:
                    if c in POST_BASE_SUBS:
                        post_subs.append(c)
                    else:
                        pre_subs.append(c)
            else:
                base = cluster[0]
                for c in cluster[1:]:
                    if c == RA or c in PRE_BASE_SUBS:
                        pre_subs.append(c)
                    elif c in POST_BASE_SUBS:
                        post_subs.append(c)
                    else:
                        post_subs.append(c)

        trailing_halant = raw.endswith(HALANT)

        # Matra
        matra = None
        if i < n and _is_matra(chars[i]) and chars[i] not in (ANUSVARA, VISARGA):
            matra = chars[i]
            raw += chars[i]
            i += 1

        # Post-modifiers (anusvara, visarga)
        post_mods = []
        while i < n and chars[i] in (ANUSVARA, VISARGA):
            post_mods.append(chars[i])
            raw += chars[i]
            i += 1

        result.append({
            'base':      base,
            'pre_subs':  pre_subs,
            'post_subs': post_subs,
            'matra':     matra,
            'post_mods': post_mods,
            'halant':    trailing_halant,
            'raw':       raw,
        })

    logger.debug(f"Segmented into {len(result)} syllables")
    return result


# =====================================================================
# 2. Robust CP1252/Cyrillic Encoder (from encode_user_correct.py)
# =====================================================================

# Unicode code points of the CP1252 0x80-0x9F characters -> their byte values.
CP1252_SPECIALS = {
    8364: 128,  # €
    8218: 130,  # ‚
    402: 131,   # ƒ
    8222: 132,  # „
    8230: 133,  # …
    8224: 134,  # †
    8225: 135,  # ‡
    710: 136,   # ˆ
    8240: 137,  # ‰
    352: 138,   # Š
    8249: 139,  # ‹
    338: 140,   # Œ
    381: 142,   # Ž
    8216: 145,  # ‘
    8217: 146,  # ’
    8220: 147,  # “
    8221: 148,  # ”
    8226: 149,  # •
    8211: 150,  # –
    8212: 151,  # —
    732: 152,   # ˜
    8482: 153,  # ™
    353: 154,   # š
    8250: 155,  # ›
    339: 156,   # œ
    382: 158,   # ž
    376: 159,   # Ÿ
}


def robust_encode(s: str) -> bytes:
    """
    Custom robust encoder that maps Cyrillic, standard CP1252,
    and special characters to their correct legacy byte values.
    
    Args:
        s (str): String containing custom symbols or Cyrillic.
        
    Returns:
        bytes: Encoded bytes representation.
    """
    res = []
    for c in s:
        o = ord(c)
        if o in CP1252_SPECIALS:
            res.append(CP1252_SPECIALS[o])
        elif 0x0400 <= o <= 0x04FF:
            # Cyrillic characters - encode using CP1251!
            try:
                b = c.encode('cp1251')[0]
                res.append(b)
            except Exception:
                res.append(63)
        elif o < 256:
            res.append(o)
        else:
            res.append(63)
    return bytes(res)
