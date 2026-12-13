"""The normalisation rules themselves."""

from __future__ import annotations

import re
import unicodedata
from functools import lru_cache

from .digits import DIGIT_MODES, convert_digits

__all__ = ["normalize", "TASHKEEL_RE", "TATWEEL_RE"]

# Tashkeel: the harakat (fatha, damma, kasra, the three tanween forms, shadda,
# sukun), the superscript alef, and the Quranic annotation marks that sit in
# the same two blocks. U+0653..U+0655 (maddah and hamza above/below) are
# included because NFC folds them into آ أ إ before this runs.
_TASHKEEL_CLASS = (
    "\u0610-\u061a"
    "\u064b-\u065f"
    "\u0670"
    "\u06d6-\u06ed"
)
TASHKEEL_RE = re.compile(f"[{_TASHKEEL_CLASS}]+")
TATWEEL_RE = re.compile("\u0640+")

# Letters written more than one way, mapped to one canonical code point.
_ALEF_FORMS = (0x0622, 0x0623, 0x0625, 0x0671)  # آ أ إ ٱ  ->  ا
_ALEF = 0x0627
_HAMZA_CARRIERS = {0x0624: 0x0648, 0x0626: 0x064A}  # ؤ -> و , ئ -> ي
_ALEF_MAQSURA = {0x0649: 0x064A}  # ى -> ي
_TA_MARBUTA = {0x0629: 0x0647}  # ة -> ه


@lru_cache(maxsize=None)
def _table(
    unify_alef: bool, unify_ya: bool, unify_hamza: bool, ta_marbuta: bool
) -> dict[int, int]:
    """Build (once per flag combination) the code-point translation table."""
    table: dict[int, int] = {}
    if unify_alef:
        for codepoint in _ALEF_FORMS:
            table[codepoint] = _ALEF
    if unify_hamza:
        table.update(_HAMZA_CARRIERS)
    if unify_ya:
        table.update(_ALEF_MAQSURA)
    if ta_marbuta:
        table.update(_TA_MARBUTA)
    return table


def normalize(
    text: str,
    *,
    strip_tashkeel: bool = True,
    strip_tatweel: bool = True,
    unify_alef: bool = True,
    unify_ya: bool = True,
    unify_hamza: bool = True,
    ta_marbuta: bool = False,
    digits: str = "keep",
) -> str:
    """Return a normalised copy of ``text``.

    Args:
        text: The text to normalise. Must be a ``str``.
        strip_tashkeel: Remove harakat, tanween, shadda, sukun, the superscript
            alef and Quranic annotation marks.
        strip_tatweel: Remove the elongation character U+0640 (ـ).
        unify_alef: Map آ أ إ ٱ to ا.
        unify_ya: Map alef maqsura ى to ي.
        unify_hamza: Map the hamza carriers ؤ to و and ئ to ي. A standalone
            hamza ء is left alone.
        ta_marbuta: Map ta marbuta ة to ه. Off by default, because it changes
            the word rather than only its spelling.
        digits: ``"keep"`` (default), ``"latin"`` or ``"arabic"``.

    Returns:
        The normalised text.

    Raises:
        TypeError: If ``text`` is not a ``str``.
        ValueError: If ``digits`` is not one of ``"keep"``, ``"latin"`` or
            ``"arabic"``.

    Example:
        >>> normalize("مُحَمَّدٌ")
        'محمد'
        >>> normalize("مصطفى ٤٢٣٥", digits="latin")
        'مصطفي 4235'
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if digits not in DIGIT_MODES:
        raise ValueError(
            f"unknown digits mode {digits!r}, expected one of {', '.join(DIGIT_MODES)}"
        )

    # NFC first, so that a decomposed alef + hamza above becomes أ and is then
    # caught by the alef rule instead of losing its hamza with the tashkeel.
    result = unicodedata.normalize("NFC", text)
    if strip_tashkeel:
        result = TASHKEEL_RE.sub("", result)
    if strip_tatweel:
        result = TATWEEL_RE.sub("", result)

    table = _table(unify_alef, unify_ya, unify_hamza, ta_marbuta)
    if table:
        result = result.translate(table)

    if digits != "keep":
        result = convert_digits(result, digits)
    return result
