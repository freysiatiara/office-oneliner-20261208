"""The Office One-Liner Open — one short joke about office life.

Writes a single office one-liner to /output/entry.txt (or the path
given by ENTRY_OUTPUT / OUTPUT_DIR / MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

JOKE = "I told my boss the report was in progress. It was. In my head. During the meeting."


def resolve_output_path():
    """Resolve the output path without relying on the working directory."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def check_joke(text):
    """Refuse to emit a joke that would break the one-liner contract.

    The entry must be a single non-empty joke of 1-280 characters once
    encoded as UTF-8. Anything else is a bug in the constant above,
    so fail loudly instead of writing a bad entry.
    """
    encoded = text.encode("utf-8")
    if not text.strip():
        raise SystemExit("error: joke is blank or whitespace-only")
    if not 1 <= len(encoded) <= 280:
        raise SystemExit(
            "error: joke is %d bytes encoded as UTF-8, outside 1-280" % len(encoded)
        )


def main():
    check_joke(JOKE)
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
