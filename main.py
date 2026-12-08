"""Write the Daily Solana Research Formula to the output directory.

The entry text lives in entry.txt next to this file; this program copies
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
after checking the competition gate: UTF-8 text of 1 to 600 characters.
"""

import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    if not (1 <= len(text) <= 600):
        print(f"entry.txt is {len(text)} characters; gate needs 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    bad = [c for c in text if ord(c) < 32 and c not in ("\n", "\t")]
    if bad:
        print(f"entry.txt holds {len(bad)} control character(s)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = f"{out_path}.tmp.{os.getpid()}"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, out_path)
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(text)} chars, md5 {hashlib.md5(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
