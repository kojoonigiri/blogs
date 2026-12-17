#!/usr/bin/env python3
"""Generate a static entry page for every published article.

GitHub Pages returns 404 for /blogs/<slug> because the site is a single-page
app. Each post gets a directory containing index.html; the SPA detects the
clean path and renders the matching post instead of the blog grid.
"""
import glob
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(ROOT, "index.html")


def is_draft(raw):
    match = re.search(r"^draft:\s*true\s*$", raw, re.MULTILINE)
    return bool(match)


def main():
    if not os.path.exists(TEMPLATE):
        sys.exit("index.html template not found")

    written = 0
    for md_path in sorted(glob.glob(os.path.join(ROOT, "content", "posts", "*.md"))):
        raw = open(md_path, encoding="utf-8").read()
        match = re.match(r"^---\n(.*?)\n---\n?", raw, re.S)
        frontmatter = match.group(1) if match else ""
        if re.search(r"^draft:\s*true\s*$", frontmatter, re.MULTILINE):
            continue
        slug = os.path.basename(md_path)[: -len(".md")]
        target_dir = os.path.join(ROOT, slug)
        os.makedirs(target_dir, exist_ok=True)
        shutil.copyfile(TEMPLATE, os.path.join(target_dir, "index.html"))
        written += 1

    print(f"[OK] generated {written} article entry pages")


if __name__ == "__main__":
    main()