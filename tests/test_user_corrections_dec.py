# -*- coding: utf-8 -*-
"""Eenadu newsroom word samples (Dec 2026): Telugu -> 4C Lipika cp1252 text."""
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
from translation_engine import translate_text


PAIRS = [
    ('కళ్యాణ్', 'ÚÛü°uéËÂ'),
    ('విజయ్', 'NáóÀª'),
    ('ఆర్థిక', 'ÎJÌÄÚÛ'),
    ('ఓదార్చారు', '×ë¯ô¦aô¢ª'),
    ('ఇళ్లు', 'ÏüŒ‰x'),
    ('భారత', 'òÅ°ô¢êŸ'),
    ('ఉపాధ్యక్షుడు', 'Ñð§ëÅ]uÉè[ª'),
    ('ఫుడ్స్', 'íÆ£±èÂq'),
    ('ప్రసిద్ధి', 'ví£ú‡CÌÄ'),
    ('దుస్సాలువ', 'ë]ªþ§qõª÷'),
    ('మధ్య', '÷ªëÅ]u'),
    ('తక్షణం', 'êŸ¤ÛéÙ'),
    ('ఆదేశాలు', 'Îë¶ø‹õª'),
    ('ద్వితీయ', 'CyBóŸª'),
    ('రామ్', 'ô¦îÂª'),
    ('శిక్షణ', 'P¤Ûé'),
    ('పెరుగుతున్న', 'šíô¢ªÞœªêŸªìo'),
    ('ప్లాంట్', 'ð§xÙæÀ'),
    ('గణేష్', 'ÞœéË¶ùÃ'),
    ('లడ్డూ', 'õè[«“'),
    ('నిమజ్జన', 'E÷ªábì'),
    ('దృష్టికి', 'ë]”ù‡dÚ¨'),
    ('పక్ష', 'í£¤Û'),
    ('జిల్లా', '>ö°x'),
    ('ప్లానింగ్', 'ð§xEÙÞÂ'),
    ('ఎస్పీ', 'Óúˆp'),
    ('శ్రీను', 'Xìª'),
    ('రెడ్డి', '·ôè…“'),
    ('వీర్రెడ్డి', 'Ov·ôè…“'),
]


@pytest.mark.parametrize("telugu,expected", PAIRS)
def test_user_word_corrections_dec(telugu, expected):
    assert translate_text(telugu) == expected
