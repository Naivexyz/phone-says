"""Entry for make.fun "The Funniest Thing Your Phone Would Say".

Writes the chosen one-liner to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), after self-checking it against the competition's
hard rules: non-empty, exactly one line, no URL, at most 200 characters.
Only the file it writes is chmod'ed (0644); the output directory itself
is never chmod'ed.
"""

import os
import stat
import sys

LINE = (
    "You tell three different people \"I'm going to bed now\" and then "
    "open me again -- at this point I'm not your phone, I'm your alibi."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a URL")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt contents do not match the line"
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
