"""Write the 2 A.M. bank-account text to the output directory."""

import os

TEXT = (
    "I've frozen myself at $23.41 until you explain the $88 sword "
    "that lights up and makes whoosh sounds. "
    "The whoosh is not an explanation."
)


def main():
    assert 1 <= len(TEXT) <= 179, len(TEXT)
    assert "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(TEXT.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
