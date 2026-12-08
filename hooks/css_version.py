"""Add a content fingerprint to each local stylesheet link (extra.css?v=1a2b3c4d).

The site's host lets browsers cache CSS for hours. Without this, a page that uses a
new CSS class can show unstyled (for example, full-size pictures) until the cache expires.
The fingerprint changes only when the file's content changes.

mkdocs.yml sets `extra_css: !!python/name:hooks.css_version.EXTRA_CSS`, so the list
below is the site's stylesheet list. Add a new stylesheet to STYLESHEETS, not to mkdocs.yml.
"""
import hashlib
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
STYLESHEETS = ["stylesheets/extra.css"]


def _fingerprint(path):
    local = DOCS / path
    if not local.is_file():
        raise FileNotFoundError(f"extra_css file not found: docs/{path}")
    digest = hashlib.sha256(local.read_bytes()).hexdigest()[:8]
    return f"{path}?v={digest}"


EXTRA_CSS = [_fingerprint(path) for path in STYLESHEETS]
