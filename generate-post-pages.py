#!/usr/bin/env python3
"""Copy the SPA entry into a directory index for every published article slug.

GitHub Pages serves /blogs/<slug>/ 404 when there is no <slug>/index.html.
The SPA renders the post from the clean path, so a static entry per slug makes
the URL real (HTTP 200) without duplicating the article.
"""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(ROOT, "index.html")
POSTS_DIR = os.path.join(ROOT, "content", "posts")


def main():
    if not os.path.exists(TEMPLATE):
        raise SystemExit("index.html template not found")
    written = 0
    for name in sorted(os.listdir(POSTS_DIR)):
        if not name.endswith(".md"):
            continue
        slug = name[: -len(".md")]
        target = os.path.join(ROOT, slug, "index.html")
        if os.path.exists(target):
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copyfile(TEMPLATE, target)
        written += 1
    print(f"[OK] created {written} static entry pages")


if __name__ == "__main__":
    main()