import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, "-m", "arabic_normalizer", *args],
        cwd=REPO_ROOT,
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


def test_normalizes_an_argument():
    result = run("مُحَمَّد")
    assert result.returncode == 0
    assert result.stdout == "محمد\n"


def test_joins_multiple_arguments():
    result = run("مصطفى", "أحمد")
    assert result.stdout == "مصطفي احمد\n"


def test_keep_tashkeel_flag():
    result = run("--keep-tashkeel", "مُحَمَّد")
    assert result.stdout == "مُحَمَّد\n"


def test_digits_flag():
    result = run("--digits", "latin", "لوحة ٤٢٣٥")
    assert result.stdout == "لوحة 4235\n"


def test_ta_marbuta_flag():
    result = run("--ta-marbuta", "مدرسة")
    assert result.stdout == "مدرسه\n"


def test_no_alef_flag():
    result = run("--no-alef", "أحمد")
    assert result.stdout == "أحمد\n"


def test_reads_stdin():
    result = run(stdin="مصطفى\n")
    assert result.stdout == "مصطفي\n"


def test_reads_a_file(tmp_path):
    source = tmp_path / "input.txt"
    source.write_text("مُحَمَّدٌ ٤٢٣٥", encoding="utf-8")
    result = run("--digits", "latin", "--file", str(source))
    assert result.stdout == "محمد 4235\n"


def test_version():
    result = run("--version")
    assert result.returncode == 0
    assert result.stdout.strip() == "arabic-normalize 1.0.0"


def test_help():
    result = run("--help")
    assert result.returncode == 0
    assert "arabic-normalize" in result.stdout
