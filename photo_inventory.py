"""Summarize photo formats and file sizes in a folder."""
import argparse
import json
from pathlib import Path

FORMATS = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp",
           ".heic": "heic", ".tif": "tiff", ".tiff": "tiff", ".dng": "dng"}


def inventory(folder):
    if not folder.is_dir():
        raise ValueError("expected an existing directory")
    report = {}
    for path in folder.iterdir():
        kind = FORMATS.get(path.suffix.lower())
        if kind and not path.is_symlink() and path.is_file():
            entry = report.setdefault(kind, {"files": 0, "bytes": 0})
            entry["files"] += 1
            entry["bytes"] += path.stat().st_size
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inventory(args.folder), indent=2, sort_keys=True))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
