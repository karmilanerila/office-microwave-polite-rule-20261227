"""Write one ultra-polite rule for the shared office microwave."""

import os

ENTRY = (
    "Please cover your lunch: since Monday I have scrubbed 14 splatters, "
    "forgiven one fish, and found homes for three abandoned yogurts."
)


def main() -> None:
    # Gate: one polite rule, 1..160 characters, punchline on the last word.
    assert 1 <= len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
