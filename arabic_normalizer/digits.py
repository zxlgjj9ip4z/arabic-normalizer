"""Conversion between Latin, Arabic-Indic and Extended Arabic-Indic digits."""

from __future__ import annotations

__all__ = ["to_latin_digits", "to_arabic_digits", "convert_digits", "DIGIT_MODES"]

# ٠١٢٣٤٥٦٧٨٩ (U+0660..U+0669), used in most Arabic-speaking countries.
ARABIC_INDIC = "٠١٢٣٤٥٦٧٨٩"
# ۰۱۲۳۴۵۶۷۸۹ (U+06F0..U+06F9), used in Persian and Urdu, and common in mixed Arabic text.
EXTENDED_ARABIC_INDIC = "۰۱۲۳۴۵۶۷۸۹"
LATIN = "0123456789"

DIGIT_MODES = ("keep", "latin", "arabic")

_TO_LATIN: dict[int, int] = {}
for _i in range(10):
    _TO_LATIN[ord(ARABIC_INDIC[_i])] = ord(LATIN[_i])
    _TO_LATIN[ord(EXTENDED_ARABIC_INDIC[_i])] = ord(LATIN[_i])
# Arabic decimal separator ٫ and thousands separator ٬ become . and ,
_TO_LATIN[0x066B] = ord(".")
_TO_LATIN[0x066C] = ord(",")

_TO_ARABIC: dict[int, int] = {ord(LATIN[_i]): ord(ARABIC_INDIC[_i]) for _i in range(10)}


def to_latin_digits(text: str) -> str:
    """Replace Arabic-Indic and Extended Arabic-Indic digits with Latin digits.

    The Arabic decimal separator ``٫`` becomes ``.`` and the Arabic thousands
    separator ``٬`` becomes ``,``.
    """
    return text.translate(_TO_LATIN)


def to_arabic_digits(text: str) -> str:
    """Replace Latin digits with Arabic-Indic digits (٠-٩).

    Only digits are converted. Punctuation such as ``.`` and ``,`` is left
    as it is.
    """
    return text.translate(_TO_ARABIC)


def convert_digits(text: str, target: str = "latin") -> str:
    """Convert digits in ``text`` to ``target`` ("latin" or "arabic")."""
    if target == "latin":
        return to_latin_digits(text)
    if target == "arabic":
        return to_arabic_digits(text)
    if target == "keep":
        return text
    raise ValueError(
        f"unknown digit target {target!r}, expected one of {', '.join(DIGIT_MODES)}"
    )
