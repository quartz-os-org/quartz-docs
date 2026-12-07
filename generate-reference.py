"""Render the pinned public libquartz header as a Markdown reference."""

import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("libquartz", type=Path, help="Path to a libquartz checkout")
    parser.add_argument("--check", action="store_true", help="Check the committed Markdown")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    revision = (root / "libquartz-revision").read_text(encoding="utf-8").strip()
    # Read the Git object so uncommitted changes cannot enter the published docs.
    header = subprocess.check_output(
        ["git", "-C", str(args.libquartz), "show", f"{revision}:quartz.h"],
        encoding="utf-8",
    ).rstrip()
    markdown = f"""# libquartz C API

This development reference includes the public declarations and their comments
from the pinned [libquartz header](https://github.com/quartz-system/libquartz/blob/{revision}/quartz.h).
The declarations are still subject to change before quartz publishes its stable ABI.

```c
{header}
```
"""

    output = root / "docs" / "reference" / "libquartz.md"
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != markdown:
            parser.exit(1, "Regenerate the libquartz reference before publishing.\n")
    else:
        output.write_text(markdown, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
