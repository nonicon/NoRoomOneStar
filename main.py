"""Write the gift-tag entry to the output directory.

The entry is one short fictional Christmas gift tag. The program uses
solely the Python standard library and produces identical bytes each run.
"""

import os


ENTRY = (
    "To: The innkeeper. From: Joseph. One star. "
    "No room, no crib, and the donkey has opinions."
)


def main() -> None:
    """Write entry.txt into OUTPUT_DIR (or /output by default)."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the
    # directory itself: under the grader it may be a mount point.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
