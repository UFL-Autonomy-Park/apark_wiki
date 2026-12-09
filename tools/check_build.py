"""Check a finished build for the page headers that hooks/page_meta.py draws.

Run after `uv run zensical build`. Usage: uv run python tools/check_build.py

Zensical does not fail the build on front-matter problems, and the header code relies on
Zensical internals (see AGENTS.md), so a Zensical update could drop every byline and
status banner without an error. This script fails (exit 1) if:
  - any page's front matter breaks the rules in hooks/page_meta.py (the same warnings the
    build prints)
  - a page with an `author` has no byline
  - a page whose status is not `active` has no status banner
  - a page with a `glance` has no "At a glance" box
  - the stylesheet link has no content fingerprint (hooks/css_version.py)
"""
import logging
import re
import sys
from pathlib import Path

import yaml

from hooks import page_meta

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"


class _Collect(logging.Handler):
    def __init__(self):
        super().__init__()
        self.messages = []

    def emit(self, record):
        self.messages.append(record.getMessage())


def front_matter(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def html_for(md):
    rel = md.relative_to(DOCS).with_suffix("")
    if rel.name == "index":
        return SITE / rel.parent / "index.html"
    return SITE / rel / "index.html"


def main():
    if not (SITE / "index.html").is_file():
        sys.exit("No build found in site/. Run `uv run zensical build` first.")

    collector = _Collect()
    page_meta.log.addHandler(collector)
    page_meta.log.propagate = False

    problems = []
    checked = 0
    for md in sorted(DOCS.rglob("*.md")):
        meta = front_matter(md)
        if not meta:
            continue
        src = str(md.relative_to(DOCS))
        if "author" in meta:
            page_meta._check(meta, src)
        page = html_for(md)
        if not page.is_file():
            continue  # not built (for example, not in the menu)
        html = page.read_text(encoding="utf-8")
        checked += 1
        if "author" in meta and 'class="page-meta"' not in html:
            problems.append(f"{src}: has an author but no byline")
        status = meta.get("status", "active")
        if status in page_meta.STATUS_BANNERS and f"page-status--{status}" not in html:
            problems.append(f"{src}: status is {status} but there is no status banner")
        if "author" in meta and isinstance(meta.get("glance"), str) and meta["glance"].strip() \
                and "At a glance" not in html:
            problems.append(f"{src}: has a glance but no At a glance box")

    problems = collector.messages + problems
    home = (SITE / "index.html").read_text(encoding="utf-8")
    if not re.search(r'extra\.css\?v=[0-9a-f]{8}', home):
        problems.append("index.html: stylesheet link has no ?v= fingerprint")

    for p in problems:
        print(p)
    if problems:
        print(f"{len(problems)} problem(s) in {checked} built pages")
        sys.exit(1)
    print(f"Page headers OK in {checked} built pages")


if __name__ == "__main__":
    main()
