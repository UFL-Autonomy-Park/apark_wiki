# Autonomy Park wiki: instructions for AI agents

Read `meta/DESIGN.md` before changing anything. It is the style guide for every editor of this wiki, and these rules come from it. Pay most attention to Code Blocks, Public-Site Safety, Technical Accuracy, and the Unknown convention.

Hard rules:

- Committing to `main` is fine. Pushing `main` publishes the site, so push only when the user says to. Small, single-purpose commits with a `docs:`/`fix:`/`chore:`/`refactor:` prefix.
- When an edit changes what a page says, set its `updated` front matter to today's date (`YYYY-MM-DD`). Fixing a link or an image path does not count (DESIGN, Front Matter).
- Never invent commands, parameters, IP addresses, or safety guidance. If unsure, write `*Unknown*{ .unknown }` in the page and ask the user.
- Never infer a page's `author`, from git history or anything else. Ask the user; if the answer is unknown, write `Unknown` (rendered red italic). The same goes for any other missing fact.
- The repo and site are public. No passwords, tokens, 2FA details, or personal data beyond what the maintainers have approved.
- Never write security findings, or how credentials are arranged, into any tracked file. If `meta/private/` exists (local, gitignored), read it for open security items and keep such notes only there. Do not push or merge `overhaul/foundation` until the maintainers have approved cleaning its history (see `meta/private/SECURITY.md`).
- Use `uv` (`uv sync`, `uv run zensical serve`). The build must end with `No issues found` and print no front-matter warnings. Zensical prints those as plain lines that start with the page's path (for example `hardware/jetsons.md: front matter is missing 'updated'`) and does not count them as issues, so read the whole output. `uv run python tools/lint_pages.py` runs the mechanical style checks.
- Follow the attachment standards in DESIGN (Media). Large binaries go through Git LFS. Use `.jpg`, never `.jpeg`.
- Use the canonical names: Autonomy Park, Indoor Lab, SCC Lab. Never "Mocap Lab", "Outdoor Lab", or NCR.
- Raw material (exports, unconverted photos, drafts) stays outside the repository until it is converted and placed in `docs/`.
- The user reviews and signs off every change.
