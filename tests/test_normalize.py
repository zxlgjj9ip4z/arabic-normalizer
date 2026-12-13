import pytest

from arabic_normalizer import normalize


@pytest.mark.parametrize(
    "raw, expected",
    [
        # alef forms
        ("أحمد", "احمد"),
        ("إبراهيم", "ابراهيم"),
        ("آمن", "امن"),
        ("ٱللَّه", "الله"),
        # alef maqsura
        ("مصطفى", "مصطفي"),
        ("هدى", "هدي"),
        # hamza carriers
        ("مؤمن", "مومن"),
        ("قائد", "قايد"),
        ("مسؤول", "مسوول"),
        # tashkeel
        ("مُحَمَّدٌ", "محمد"),
        ("هٰذا", "هذا"),
        # tatweel
        ("محـــمد", "محمد"),
        # already normal
        ("علي", "علي"),
    ],
)
def test_default_rules(raw, expected):
    assert normalize(raw) == expected


def test_full_basmala():
    assert normalize("بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ") == "بسم الله الرحمن الرحيم"


def test_ta_marbuta_kept_by_default():
    assert normalize("مدرسة") == "مدرسة"


def test_ta_marbuta_option():
    assert normalize("مدرسة", ta_marbuta=True) == "مدرسه"


def test_standalone_hamza_is_kept():
    assert normalize("شيء") == "شيء"


def test_keep_tashkeel():
    assert normalize("مُحَمَّد", strip_tashkeel=False) == "مُحَمَّد"


def test_keep_tatweel():
    assert normalize("محـــمد", strip_tatweel=False) == "محـــمد"


def test_rules_can_be_turned_off():
    assert normalize("مصطفى", unify_ya=False) == "مصطفى"
    assert normalize("أحمد", unify_alef=False) == "أحمد"
    assert normalize("مؤمن", unify_hamza=False) == "مؤمن"


def test_decomposed_alef_is_composed_before_unifying():
    # alef followed by a combining hamza above is the same letter as أ
    assert normalize("ا\u0654حمد") == "احمد"


@pytest.mark.parametrize(
    "text",
    ["مُحَمَّدٌ ٤٢٣٥", "مصطفى محـــمد", "بِسْمِ ٱللَّهِ", "Fleet 42 — ABC"],
)
def test_idempotent(text):
    once = normalize(text)
    assert normalize(once) == once


def test_digits_modes():
    assert normalize("٤٢٣٥", digits="latin") == "4235"
    assert normalize("123", digits="arabic") == "١٢٣"
    assert normalize("٤٢٣٥", digits="keep") == "٤٢٣٥"


def test_digits_within_arabic_text():
    assert normalize("رقم اللوحة ٤٢٣٥", digits="latin") == "رقم اللوحة 4235"


def test_latin_text_untouched():
    text = "Fleet 42 - ABC 123"
    assert normalize(text) == text


def test_whitespace_is_preserved():
    assert normalize("  نص  ") == "  نص  "


def test_empty_string():
    assert normalize("") == ""


def test_non_str_raises():
    with pytest.raises(TypeError):
        normalize(None)  # type: ignore[arg-type]


def test_unknown_digit_mode_raises():
    with pytest.raises(ValueError):
        normalize("نص", digits="roman")
