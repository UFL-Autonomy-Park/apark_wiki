# Autonomy Park wiki: instructions for AI agents

Read `meta/DESIGN.md` before changing anything. It is the style guide for every editor of this wiki, and these rules come from it. Pay most attention to Code Blocks, Public-Site Safety, Technical Accuracy, and the Unknown convention.

Hard rules:

- Committing to `main` is fine. Pushing `main` publishes the site, so push only when the user says to. Small, single-purpose commits with a `docs:`/`fix:`/`chore:`/`refactor:` prefix.
- When an edit changes what a page says, set its `updated` front matter to today's date (`YYYY-MM-DD`). Fixing a link or an image path does not count (DESIGN, Front Matter).
- Never invent commands, parameters, IP addresses, or safety guidance. If unsure, write `*Unknown*{ .unknown }` in the page and ask the user.
- Never infer a page's `author`, from git history or anything else. Ask the user; if the answer is unknown, write `Unknown` (rendered red italic). The same goes for any other missing fact.
- The repo and site are public. No passwords, tokens, 2FA details, or personal data beyond what the maintainers have approved.
- Never write security findings, or how credentials are arranged, into any tracked file. If `meta/private/` exists (local, gitignored), read it for open security items and keep such notes only there. Do not push or merge `overhaul/foundation` until the maintainers have approved cleaning its history (see `meta/private/SECURITY.md`).
- Use `uv` (`uv sync`, `uv run zensical serve`). `uv run zensical build --clean --strict` must end with `No issues found`, and then `uv run python tools/check_build.py` must pass: publishing runs both and stops on broken links, front-matter problems, or missing bylines and banners. Do not rely on the build output for front matter: Zensical caches pages and prints a front-matter line (for example `hardware/autonomy-park/jetsons.md: front matter is missing 'updated'`) only when it re-renders that page, and never counts it as an issue. `check_build.py` checks every page. `uv run python tools/lint_pages.py` runs the mechanical style checks.
- Zensical is pinned to an exact version in `pyproject.toml`. Do not upgrade it without the user's approval. `hooks/page_meta.py` draws every page's byline, "At a glance" box and status banners (Draft, Deprecated, Status unknown) through Zensical internals (`zensical.extensions.context`), not a documented feature. If that internal part changes, the banners disappear and the build does not complain. After any Zensical upgrade, build and confirm that `hardware/autonomy-park/jetsons/` still shows its Draft banner, byline and "At a glance" box, and that the number of pages with a byline equals the number of pages with an `author` in their front matter.
- Follow the attachment standards in DESIGN (Media). Large binaries go through Git LFS. Use `.jpg`, never `.jpeg`.
- Use the canonical names: Autonomy Park, Indoor Lab, SCC Lab. Never "Mocap Lab", "Outdoor Lab", or NCR.
- Raw material (exports, unconverted photos, drafts) stays outside the repository until it is converted and placed in `docs/`.
- The user reviews and signs off every change.
