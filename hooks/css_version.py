"""Add a content fingerprint to each local stylesheet link (extra.css?v=1a2b3c4d).

The site's host lets browsers cache CSS for hours. Without this, a page that uses a
new CSS class can show unstyled (for example, full-size pictures) until the cache expires.
The fingerprint changes only when the file's content changes.
"""
import hashlib
from pathlib import Path


def on_config(config):
    docs = Path(config["docs_dir"])
    versioned = []
    for entry in config["extra_css"]:
        path = str(entry)
        local = docs / path
        if "?" not in path and local.is_file():
            digest = hashlib.sha256(local.read_bytes()).hexdigest()[:8]
            path = f"{path}?v={digest}"
        versioned.append(path)
    config["extra_css"] = versioned
    return config
