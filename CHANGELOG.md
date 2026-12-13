# Changelog

## 1.0.0 (2026-12-13)

First release.

- `normalize()` with independent switches for alef forms, alef maqsura,
  hamza carriers, ta marbuta, tashkeel and tatweel.
- `to_latin_digits()`, `to_arabic_digits()` and `convert_digits()` for
  Arabic-Indic (٠-٩) and Extended Arabic-Indic (۰-۹) digits.
- `arabic-normalize` command-line tool, reading from arguments, a file or
  standard input.
- Test suite covering every rule and the CLI.
