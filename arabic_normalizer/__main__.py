"""Allow ``python -m arabic_normalizer``."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
