# -*- coding: utf-8 -*-
"""Legacy (4C Lipika) -> Unicode decoding tests."""
import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from translation_engine import translate_text, de_render  # noqa: E402
from linguistic_utils import robust_encode  # noqa: E402
from keymap import type_keys  # noqa: E402
from test_user_corrections_dec import PAIRS as DEC_PAIRS  # noqa: E402
from test_user_corrections_aug22 import USER_CORRECTIONS as AUG_PAIRS  # noqa: E402


@pytest.mark.parametrize("telugu,legacy", DEC_PAIRS + AUG_PAIRS)
def test_newsroom_output_decodes_back(telugu, legacy):
    decoded = de_render(robust_encode(legacy))
    # Either the original spelling, or a spelling that prints identically.
    assert decoded == telugu or translate_text(decoded) == legacy


# Words as typed with the 4C Lipika phonetic driver (how real legacy files were made).
TYPED = [
    ("కర్మ", "karma"), ("రాజు", "rAju"), ("లజ్జ", "lajja"), ("ఆశ్చర్యం", "AScaryaM"),
    ("స్త్రీ", "stree"), ("రాష్ట్రం", "rAshTraM"), ("లక్ష్మి", "laxmi"), ("కృత్రిమ", "kRUtrima"),
    ("ఏకాగ్రత", "EkAgrata"), ("విజ్ఞానం", "viJAnaM"), ("భోజనం", "bhOjanaM"), ("ప్రజలు", "prajalu"),
]


@pytest.mark.parametrize("telugu,keys", TYPED)
def test_keymap_typed_text_decodes(telugu, keys):
    assert de_render(bytes(type_keys(keys))) == telugu


def test_line_breaks_are_kept():
    text = "రాజు\nకర్మ"
    assert de_render(robust_encode(translate_text(text))) == text


def test_visarga_round_trip():
    assert de_render(robust_encode(translate_text("దుఃఖం"))) == "దుఃఖం"
