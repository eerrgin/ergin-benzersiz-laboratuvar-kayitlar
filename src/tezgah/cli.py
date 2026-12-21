"""Count lines in a notebook.

    python -m tezgah.cli say <dosya>
"""

import sys

from tezgah.dolap.defter import Defter


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in {"-h", "--help"}:
        print("kullanim: tezgah say <dosya>")
        return 0
    if args[0] == "say" and len(args) == 2:
        print(len(Defter(args[1]).oku()))
        return 0
    print("bilinmeyen komut")
    return 2
