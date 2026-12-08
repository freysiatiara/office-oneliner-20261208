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


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
