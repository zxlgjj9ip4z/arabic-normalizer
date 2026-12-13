import pytest

from arabic_normalizer import convert_digits, to_arabic_digits, to_latin_digits


def test_arabic_indic_to_latin():
    assert to_latin_digits("٠١٢٣٤٥٦٧٨٩") == "0123456789"


def test_extended_arabic_indic_to_latin():
    assert to_latin_digits("۰۱۲۳۴۵۶۷۸۹") == "0123456789"


def test_arabic_separators_to_latin():
    assert to_latin_digits("١٢٫٥") == "12.5"
    assert to_latin_digits("١٬٠٠٠") == "1,000"


def test_latin_to_arabic_indic():
    assert to_arabic_digits("2026") == "٢٠٢٦"


def test_arabic_conversion_leaves_punctuation_alone():
    # only the digits change; the decimal point stays an ASCII period
    assert to_arabic_digits("12.5") == "١٢.٥"
    assert to_arabic_digits("1,000") == "١,٠٠٠"


def test_round_trip():
    assert to_arabic_digits(to_latin_digits("١٢٣٤٥")) == "١٢٣٤٥"


def test_mixed_text():
    assert to_latin_digits("لوحة ٤٢٣٥ / ۱۲۳") == "لوحة 4235 / 123"


def test_convert_digits_keep():
    assert convert_digits("٤٢٣", "keep") == "٤٢٣"


def test_convert_digits_default_is_latin():
    assert convert_digits("٤٢٣") == "423"


def test_convert_digits_unknown_target():
    with pytest.raises(ValueError):
        convert_digits("٤٢٣", "roman")
