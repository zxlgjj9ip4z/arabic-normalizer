"""Normalise Arabic text: unify letter forms, strip tashkeel and tatweel,
and convert between Arabic-Indic and Latin digits."""

from .digits import (
    ARABIC_INDIC,
    DIGIT_MODES,
    EXTENDED_ARABIC_INDIC,
    convert_digits,
    to_arabic_digits,
    to_latin_digits,
)
from .normalize import TASHKEEL_RE, TATWEEL_RE, normalize

__version__ = "1.0.0"

__all__ = [
    "normalize",
    "convert_digits",
    "to_latin_digits",
    "to_arabic_digits",
    "TASHKEEL_RE",
    "TATWEEL_RE",
    "ARABIC_INDIC",
    "EXTENDED_ARABIC_INDIC",
    "DIGIT_MODES",
    "__version__",
]
