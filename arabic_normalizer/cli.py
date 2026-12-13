"""Command-line interface: ``arabic-normalize``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .digits import DIGIT_MODES
from .normalize import normalize

EPILOG = """examples:
  arabic-normalize "مُحَمَّد"
  arabic-normalize --digits latin "لوحة ٤٢٣٥"
  arabic-normalize --keep-tashkeel "مُحَمَّد"
  echo "مصطفى" | arabic-normalize
  arabic-normalize --file input.txt > normalized.txt
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="arabic-normalize",
        description="Normalise Arabic text: unify alef/ya/hamza forms, strip "
        "tashkeel and tatweel, convert Arabic-Indic digits.",
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "text",
        nargs="*",
        help="text to normalise; omit it to read standard input",
    )
    parser.add_argument(
        "-f",
        "--file",
        type=Path,
        help="read the text from this file (UTF-8) instead of the arguments",
    )
    parser.add_argument(
        "--digits",
        choices=DIGIT_MODES,
        default="keep",
        help="digit handling: keep (default), latin, or arabic",
    )
    parser.add_argument(
        "--ta-marbuta",
        action="store_true",
        help="also map ta marbuta ة to ه",
    )
    parser.add_argument(
        "--keep-tashkeel",
        action="store_true",
        help="keep harakat and other diacritics instead of stripping them",
    )
    parser.add_argument(
        "--keep-tatweel",
        action="store_true",
        help="keep the elongation character ـ instead of stripping it",
    )
    parser.add_argument(
        "--no-alef",
        dest="unify_alef",
        action="store_false",
        help="leave آ أ إ ٱ as they are",
    )
    parser.add_argument(
        "--no-ya",
        dest="unify_ya",
        action="store_false",
        help="leave alef maqsura ى as it is",
    )
    parser.add_argument(
        "--no-hamza",
        dest="unify_hamza",
        action="store_false",
        help="leave the hamza carriers ؤ ئ as they are",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.file is not None:
        try:
            text = args.file.read_text(encoding="utf-8")
        except OSError as exc:
            parser.error(f"cannot read {args.file}: {exc.strerror}")
        except UnicodeDecodeError:
            parser.error(f"{args.file} is not valid UTF-8")
    elif args.text:
        text = " ".join(args.text)
    else:
        text = sys.stdin.read()

    result = normalize(
        text,
        strip_tashkeel=not args.keep_tashkeel,
        strip_tatweel=not args.keep_tatweel,
        unify_alef=args.unify_alef,
        unify_ya=args.unify_ya,
        unify_hamza=args.unify_hamza,
        ta_marbuta=args.ta_marbuta,
        digits=args.digits,
    )
    sys.stdout.write(result)
    if not result.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
