#!/usr/bin/env python3
"""One-Line Programmer Horoscope — entrypoint.

Reads a horoscope line from a text file and prints it.
Usage:
  python3 main.py                print the line in horoscope.txt
  python3 main.py other.txt      print the line in another file
  python3 main.py --line 2       print line 2 of the file
  python3 main.py --help         show this help
"""
import sys
from pathlib import Path


def main(argv):
    here = Path(__file__).resolve().parent
    filename = "horoscope.txt"
    line_no = 1

    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("-h", "--help"):
            print(__doc__.strip())
            return 0
        elif arg == "--line" and i + 1 < len(argv):
            i += 1
            try:
                line_no = max(1, int(argv[i]))
            except ValueError:
                line_no = 1
        elif not arg.startswith("--"):
            filename = arg
        i += 1

    path = Path(filename)
    if not path.is_absolute():
        path = here / filename
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"no such file: {filename}", file=sys.stderr)
        return 1

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        print("nothing to read: the file has no horoscope line", file=sys.stderr)
        return 1

    if line_no > len(lines):
        print(
            f"only {len(lines)} line(s) in {filename}; showing the last one",
            file=sys.stderr,
        )
    print(lines[min(line_no, len(lines)) - 1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
