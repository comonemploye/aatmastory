#!/usr/bin/env python3
import os
import re
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: prepare_pages.py SITE_DIR BASE_PATH")

    site_dir = Path(sys.argv[1]).resolve()
    base_path = sys.argv[2]
    if not re.fullmatch(r"/[A-Za-z0-9._-]+/", base_path):
        raise SystemExit(f"invalid project-site base path: {base_path!r}")

    html_reference = re.compile(r'(\b(?:href|src|content)=["\'])/(?!/)')
    json_reference = re.compile(r'("url"\s*:\s*")/(?!/)')
    css_reference = re.compile(r'(url\(["\']?)/(?!/)', re.IGNORECASE)

    for root, dirs, files in os.walk(site_dir):
        dirs[:] = [directory for directory in dirs if directory != ".git"]
        for filename in files:
            path = Path(root, filename)
            if path.suffix.lower() not in {".html", ".css"}:
                continue
            text = path.read_text(encoding="utf-8")
            updated = html_reference.sub(rf"\1{base_path}", text)
            updated = json_reference.sub(rf"\1{base_path}", updated)
            updated = css_reference.sub(rf"\1{base_path}", updated)
            if updated != text:
                path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
