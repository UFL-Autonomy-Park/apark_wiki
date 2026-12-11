# Wiki Design Guide

The style guide for everyone who edits this wiki, people and AI agents alike. It lives in `meta/`, so it is not published on the site, but the repository is public. Follow it; if a rule is wrong, change the rule here in its own commit.

## Purpose and Audience

The wiki is the **directory and companion** to the software stacks in
[github.com/UFL-Autonomy-Park](https://github.com/UFL-Autonomy-Park/). The repos say
*what the code does*; the wiki says *how to get the robot, network, and lab into a state where
the code works*, plus hard-won knowledge that would otherwise leave with a graduate student.

Design assumptions, in priority order:

1. **People do not read.** They arrive with a task, skim, and act. Put the thing that hurts
   them if missed at the top, short, and visually loud.
2. **Documented-but-unknown beats undocumented.** Pages may say "status unknown". Never leave a
   gap silent.
3. **Staleness is the main enemy.** Every page says who wrote it and when it was last true.
4. **The site is public.** No secrets, ever (see [Public-Site Safety](#public-site-safety)).

## Information Architecture

Organize by what the reader is trying to do, not by who owns the hardware.

| Tab | Contents |
|---|---|
| **Start Here** | Orientation: contacts, safety, incident reports, rules, spaces, access (a sub-group), scheduling, editing the wiki, FAQ |
| **Robots** | One nav group per platform, all in the same order (see [Page Types](#page-types)) |
| **Hardware** | Equipment that is not a robot: computers, Jetsons, controllers, RTK ground station, mocap, cameras, weather station |
| **Networking** | Network gear, IP reservations, time sync, VPN, file backup server, NTRIP caster |
| **Software** | What we install and how: software list, flight practice, GitHub guide, virtual machines, simulation, upgrades |

- Explicit `nav:` in `mkdocs.yml`, with top-level tabs. Folders mirror it: `start-here/` (with `access/`), `robots/`, `hardware/`, `networking/`, `software/`.
- A tab may have a landing page: an `index.md` in the tab's folder, listed first and without a title in its `nav:` group (`navigation.indexes` is on), so the tab opens it. List it a second time, right after, as `Overview: <tab>/index.md`, so the sidebar also links to it. The Robots landing page is the model: pictures, names and place tags, minimal text, no links (the navigation bar does that job).

## Two Facilities, Always Say Which

| | Autonomy Park | Indoor Lab |
|---|---|---|
| What | UF Energy Park field site (University resource) | MAE-A 313, motion-capture lab |
| Ownership | University | Dr. Kamalapurkar's research group; **not** a university resource |
| Network | Starlink LAN | Private LAN, not connected to the internet |
| Indoor flights | n/a | **Bebop only**, for safety |

Every page declares `applies_to: [apark]`, `[indoor-lab]`, or both, and renders a badge.
The lab in charge is the **Systems, Cognition, and Control (SCC) Lab**, Dr. Rushikesh
Kamalapurkar. The former Nonlinear Controls and Robotics (NCR) Lab / Dr. Dixon are no longer
affiliated and do not appear.

### Names (Hard Rule)

Pick one name per thing and never vary it, so a search finds everything and a newcomer never wonders whether two names are one place.

| Write | It means | Do not write |
|---|---|---|
| **Autonomy Park** (after the first mention, *the Park* is fine) | The outdoor field site at the UF Energy Park, a university resource | A Park, the outdoor lab, Outdoor Lab |
| **Indoor Lab** (first mention on a page: *the Indoor Lab (MAE-A 313)*) | The indoor motion-capture lab in MAE-A 313; belongs to Dr. Kamalapurkar's research group and is not a university resource | Mocap Lab, indoor mocap lab, the indoor lab (lowercase), the lab, MAE-A 313 alone |
| **SCC Lab** (first mention: *the Systems, Cognition, and Control (SCC) Lab*) | The research group (Dr. Kamalapurkar's) that runs both facilities | SCC's lab, our lab, the lab |
| **Husky A200** (title: Clearpath Husky A200) | The large Clearpath wheeled robot | Husky |
| **Jackal UGV** (title: Clearpath Jackal UGV) | The small Clearpath wheeled robot | Jackal |
| *(nothing)* | The former NCR Lab / Dr. Dixon's group | NCR, NCR Lab, Nonlinear Controls and Robotics. If a history sentence is ever truly needed, ask the people on the Contacts page first. |

Rules:
- *Indoor Lab* and *Autonomy Park* are places. *SCC Lab* is people. A page never says "the lab" by itself; it names the place or the group.
- **MAE-A 313** is a room number: use it for directions and room access, not as the name of the lab.
- Device hostnames such as `Husky706` or `Jackal570` are real identifiers and stay as they are. Where a literal name must stay because it is a real identifier (the `NCRLab` Wi-Fi SSID, a Drive document title), keep it **inside code formatting** and add *(legacy name)* the first time. Everything else gets the new name.
- Equipment keeps its own name (a computer called Steve is "Steve", not "the NCR computer").

## Admonitions

Use exactly these four. If unsure, go *down* a level.

| Type | Use when | Rule of thumb | Example |
|---|---|---|---|
| `danger` | Can injure a person or destroy expensive equipment | **Rare.** About one per page at most | Charging a swollen LiPo; arming with props on at a bench |
| `warning` | Will waste time or break the experiment if missed | Starts with the consequence | Skipping the DDS profile: nodes won't discover each other |
| `note` | Neutral context the reader may need | No urgency | Where a config file lives |
| `tip` | Optional shortcut | | A faster way to flash |

Style:
- Give every admonition a **short title** that states the point (`!!! warning "Props Off for Bench Tests"`).
- **No ALL-CAPS paragraphs** in the body. The type already shouts.
- One idea per box. No lists longer than 3 items inside one.
- Do not use `note` for something dangerous because it "felt like a note".
- The `abstract` type is reserved for the At a Glance box.

Syntax:
```markdown
!!! danger "Never Charge a Swollen Battery"
    Isolate it in the ammo can and tell a lab lead.
```

### Shared Warnings (Snippets)

A warning that appears on more than one page lives **once** in `snippets/` (repo root, not published) and every page includes it with a line such as `--8<-- "flight-modes-danger.md"` at the start of a line. Never copy-paste warning text between pages: copies drift, and a safety warning that differs between pages is dangerous. To change it, edit the snippet.

## Page Types

**Robot pages in the nav.** Every robot (or maker) has one nav group. Its pages come in this order, when they exist: **Overview** (picture, fleet, manual), **Known Issues**, **Set Up**, **Operate**, **Autonomy**, **Maintain**. A type with two or more pages gets its own nav sub-group and its own folder; a type with one page sits directly in the robot's group and folder. Makers with several robots (Freefly, Clearpath, Unitree) have a maker overview page first, and retired robots sit under a **Retired** group. Case study files drop the `case-study-` prefix, because their folder says it.

**How-to page**: goal sentence, prerequisites, numbered steps, "if it didn't work".

### The At a Glance Box

**At a glance** is a 5-second answer to *"what is this, and why do I care?"*. It is **not** an overview or a summary of the page. It is one or two plain sentences, written in front matter as `glance:`, and drawn automatically as an `abstract` admonition directly under the byline.

- Start from the reader's stake: who is affected, and what is expected or at risk.
- No bullet lists, no links, no jargon the reader may not have yet.
- If it takes more than about 40 words, the page is trying to be two pages.
- Example (this wiki's edit guide): *"All users of the Autonomy Park and the Indoor Lab are expected to track their hardware issues, document useful facts, and correct errors in this wiki. This guide teaches how to edit it."*
- Prerequisites, repos and gotchas go in the page's own first section or in an admonition, not here.

## Front Matter (the Byline)

Every page, no exceptions. Rendered by `hooks/page_meta.py`, which Zensical loads as a Markdown extension; the build prints a line for a missing or invalid field when it re-renders that page, and `tools/check_build.py` (run before every publish) checks every page and fails on them.

```yaml
---
title: Bebop Startup
author: Jane Doe
updated: 2026-10-21
status: active
applies_to: [indoor-lab]
glance: >-
  One or two plain sentences: what this is and why the reader should care.
---
```

| Key | Required | Meaning |
|---|---|---|
| `title` | yes | Page title. The hook inserts the H1 from it if the page has none. |
| `author` | yes | Real name(s), comma-separated, of the people who wrote the page. If nobody knows, write `Unknown`. |
| `updated` | yes | Last time the content changed (`YYYY-MM-DD`). |
| `status` | no | `active` (default), `deprecated`, `draft`, `unknown`. Anything but `active` shows a banner; `status_note` replaces the banner's default text. |
| `applies_to` | no | `[apark]`, `[indoor-lab]`, or both. Omit for pages that are not facility-specific (such as editing the wiki). |
| `glance` | on every robot, procedure and how-to page | One or two sentences (a string), see [The At a Glance Box](#the-at-a-glance-box). |

Rules:
- **Never infer `author`.** Not from `git log`, not from file contents, not from PDF metadata. The author is whoever the page's writers or the wiki maintainers (on the Contacts page) say it is. Git history may be offered to them as a hint, but they decide. If nobody knows, the page says `Unknown`.
- `updated` may be taken from `git log` (it is a recorded fact, not a guess). If it truly cannot be established, write `Unknown`.
- Any edit that changes meaning bumps `updated`. Fixing a link or an image path does not. There is no `verified` field: the date updated is the only staleness signal on the site.

### The Unknown Convention

A missing fact is written as **<em class="unknown">Unknown</em>**, in red italics, never left blank and never guessed. It applies to authors, dates, versions, IPs, owners, statuses.

- In front matter: `author: Unknown`. The byline draws it red italic automatically.
- In page text: `*Unknown*{ .unknown }`. Example: `PX4 version: *Unknown*{ .unknown } as of 2026-10-21.`
- When a fact is unknown *and* someone could find it out, add the next step in plain words: *Unknown. Ask the people on the Contacts page.*
- Unknowns are a feature: they tell the next person what to fix. A page full of red *Unknown*s is more useful than a page that quietly guesses.

## Media

**Attachment types.** One format per kind of file. Convert anything else before you commit it.

| Kind | Standard | Convert from |
|---|---|---|
| Photos | `.jpg`, 1600 px or less on the long side, in Git LFS | `.heic`, `.avif`, `.jpeg`, `.tif`, `.webp` |
| Screenshots | `.png`, cropped to the relevant window, under 1 MB | `.bmp`, `.gif` stills |
| Drawn diagrams | `.svg` where we can draw them, otherwise `.png` | |
| Images that need transparency (logos) | `.png`, 1600 px or less wide | `.webp` |
| Video | `.mp4` (H.264), muted, short clips only, 1280 px wide or less, in Git LFS. Longer video goes on YouTube with a text summary | `.mov`, `.avi`, `.mkv` |
| Manuals | `.pdf`, vendor-authored only. Lab-written content becomes a page | `.docx`, `.pptx` |

- `.webp` is not used anywhere. `.png` stays out of Git LFS, so keep each one small (a `.png` over 1 MB should be a `.jpg`, or reduced).
- When you turn a transparent `.png` into a `.jpg`, put it on a white background first. A plain conversion can turn the transparent areas black, which browsers show when they draw the picture smaller.
- Convert video with `ffmpeg -i in.mov -an -vf scale=1280:-2 -c:v libx264 -crf 28 -pix_fmt yuv420p -movflags +faststart out.mp4`.
- **No HDR video.** Phones (iPhones by default) record HDR (HLG or PQ, BT.2020 colour). On an HDR screen the browser plays it far brighter than the page around it, so the rest of the screen looks dark. The command above keeps the HDR tags, so convert an HDR clip to SDR with `ffmpeg -i in.mov -an -vf "scale=1280:-2,colorspace=all=bt709:iall=bt2020:itrc=bt2020-10:irange=tv:range=tv:format=yuv420p" -c:v libx264 -crf 28 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart out.mp4`. `tools/lint_pages.py` flags any HDR `.mp4` in `docs/`.
- Embed a clip that should play by itself like this: `<video src="..." autoplay loop muted playsinline controls width="100%"></video>`. In raw HTML the path is relative to the built page, not to the `.md` file, so check it in the built site.
- Put the date in a clip's caption.

**Images**
- Store in `docs/images/<topic>/`, lowercase-hyphenated names, named by content, not by camera.
- Alt text is mandatory and describes *what to notice*, not "image".
- **All figures are formatted the same way.** Widths: `60%` for screenshots, `50%` for photos of parts, `80%` for plan-view diagrams. A one-line italic caption is required for standalone figures (photos, maps, diagrams) and not used for step-by-step screenshots, where the step text is the caption.
- Standard syntax: `![Alt text](../../images/homebrew/esc-finish.jpg){ width="60%" }`. Caption in the line below, in italics.
- Screenshots of UIs: crop to the relevant window; **blur credentials and personal names**.
- Check every image with `uv run zensical serve`; a broken path is a build warning.

**Video**
- Short clips (< 60 s, < 20 MB, muted) can be stored in Git LFS as `.mp4`. Anything longer: upload it as an unlisted YouTube video and embed it with a title and a one-line description of what to watch for.
- Always give a text summary beneath a video; people skip videos.

**PDFs, and content that lives outside the wiki**
- **Lab-authored content is a page, never a PDF or a Drive file.** Pages are searchable, editable, versioned, and show up in the nav. A PDF export of a Google Doc is a snapshot that nobody updates.
- **Vendor manuals stay PDF** (we do not rewrite Unitree's manual). They live beside the page that cites them, are LFS-tracked, and the page links the PDF *and* says which section matters and what our lab does differently.
- A slide deck may stay a PDF download only if the page holds the full text too.
- Google Drive and Sheets links are a temporary state: move their content into a page or a table here.
- Link to other wiki pages with relative `.md` paths; never hard-code `https://autonomypark.org/...` (it breaks on any rename and cannot be checked by the build).

**Standalone links are buttons**
- When a link is the point of a line (a map, a download, a form, a sign-up), make it a button: `[Label](url){ .md-button }`. Buttons are rounded site-wide (`extra.css`); never style one differently.
- Use a short label (what it opens, not "click here"). Links inside sentences stay ordinary links.
- Consecutive buttons sit on adjacent lines.

## Lists, Tables, Code

**Dates are ISO everywhere:** `YYYY-MM-DD` in every table, sentence and front matter, never `08/21/2025`.

**Tables of equipment have a Last Updated column**, named exactly that and placed last: inventories and fleet tables (robots, batteries, computers, radios). Reference tables (parameters, status codes, pinouts, glossaries, settings) do not.

**Robot tables have a Ready to Fly column:** every table that lists individual robots has a **Ready to Fly** column (✅ / ❌, or *Unknown*). Ground robots use **Ready to Use** instead. Put it right after the robot's name, as on the Bebop Known Issues page. Do not guess the value.

- Numbered lists only for ordered procedures; bullets otherwise. Keep bullets parallel in grammar.
- Tables for anything with three or more attributes per item (robots, batteries, IPs).
- **No numbers in headings.** Never write `1.0 Files` or `5.1 Binding`. Refer to a section by its name, with a link (`[Files](#files)`). The lint rejects numbered headings.

### Code Blocks (Hard Rules)

Every copyable block follows all of these:

1. **No comments inside a block.** No `#` lines, no trailing `# explanation`, in command blocks and in blocks that show a file to copy (YAML, config). Explain in the sentence *before* the block. If a file's own comment lines matter, say so in a sentence. Shown program output is not a command: describe it in a sentence instead of pasting long output. `tools/lint_pages.py` checks every fenced block.
2. **One block does one thing.** Commands that always run together, with nothing to read, decide or edit in between, share a block. Test it as a lazy reader would: *paste the whole block and walk away; is the result what the sentence above promised?* Split a block when any of these is true:
    - the reader must look at output or make a choice between commands;
    - the commands run on different machines or in different terminals;
    - the commands have different purposes (switching a branch is not committing);
    - one command publishes or cannot be undone (`git push`): it gets its own block.
3. **No commands in running text.** Never write "run `git lfs pull`" in a sentence. Put the command in its own block. Inline code is for file names, paths, identifiers, UI labels, and quoted output only.
4. **No prompt characters** (`$`, `>`) and no output mixed into a command block. Show output in a separate block labeled as output.
5. **Placeholders follow one of two conventions, never a third:**
    - **One-off value:** `<your-thing-here>`, explained in the sentence before the block.
    - **Value reused many times in a section:** set it once, in its own block at the start of the section, as an environment variable (for example `export HOMEBREW_NUMBER=05`). Every later command uses the variable (`$HOMEBREW_NUMBER`). The sentence before the variable block says what to set it to and that it must be set again in every new terminal.
6. Always give the fence a language (`bash`, `powershell`, `yaml`).
7. **Say which operating system.** A page whose commands run on a lab computer says so once, near the top: "Everything on this page runs on a Linux computer." Say Linux, not a version; the Ubuntu version is on Software We Use. A page whose steps differ by OS uses tabs (see [Operating-System Tabs](#operating-system-tabs)).
8. **Say where the block runs.**
    - **One computer:** state the computer and the working directory once at the top of the section ("Everything below runs on your laptop, inside the `apark_wiki` folder"), and again whenever either changes.
    - **Two or more computers** (for example SSH into a robot): **every** block carries a title naming the computer and, if it matters, the directory, in the form `title="Jetson · ~/ros2_ws"` (computer, a middle dot, directory). Use the same computer names on every page.

Example of the split:

- Block 1: `git switch -c <branch-name>`
- Block 2: `git add` and `git commit` together
- Block 3: `git push`

## Public-Site Safety

The repo and the site are public, and git history is permanent. Therefore:

1. **Never commit** passwords, tokens, Wi-Fi keys, router admin passwords, 2FA details, or shared-account credentials. State only *how to request access* and *who to ask* (link the Contacts page).
2. IP addresses, SSIDs, router models and room numbers may be published. Device serials, asset-tag and decal numbers, keycodes and personal contact details may not, unless the maintainers approve.
3. Personal data (rosters, phone numbers) stays out of the repo.
4. **Security findings and descriptions of how credentials are arranged are never written into any tracked file.** Tell the maintainers directly; keep any local notes in `meta/private/` (gitignored).
5. If a secret is committed by mistake: tell the maintainers immediately and rotate the secret. Deleting the file does not remove it from history.

## Technical Accuracy

Robot instructions can break equipment or hurt people. Therefore:
- Never invent a command, parameter, IP address or safety rule. If you do not know, write *Unknown* and find out.
- Content that no expert has checked is marked `status: draft` until an author verifies it. A placeholder is fine; confident-but-wrong is not.
- Do not change a command, a parameter value, a safety message's severity, or a step order on someone else's page without checking with its author or the maintainers, and say what you changed in the commit message.
- Facts of record (2026-10-21): only the Bebop flies indoors; the Homebrew is outdoor-only; the Go1 is the only robot safe in either place; ROSbots are indoor-only; all Jetsons run JetPack 6.0 rev 2; lab computers run Ubuntu 22.04 with ROS 2 Humble (Python 3.10) and Gazebo Harmonic (latest minor). Versions live in one place: the Software We Use page.

## Tone

**Titles are Title Case.** Page titles, nav labels, and every heading: capitalize every word except *a, an, the, and, or, but, nor, of, in, on, to, for, with, at, by, from, as, vs., into, onto*, which stay lowercase unless first, last, or right after a colon. Everything else is capitalized, including *Is*, *Not*, *If*, and *Up* ("Do Not Set", "Back Up Your Parameters"). Words inside backticks, product spellings (`macOS`, `uXRCE`, `myMAE`), and acronyms keep their own form.

- No ALL CAPS headings.
- Tutorial steps are numbered list items, never headings: no `Step 1:` or `### 1. Do this` headings.
- No `# H1` in the page body: the theme shows the page title, and body headings start at `##`.

**Never write "ask the admin" (or "ask someone").** Name the people and link the [Contacts](../docs/start-here/essentials/contacts.md) page. If a person is not on that page, they are not the answer. Pages that depend on a person (for example a password holder) link to Contacts too, so a staffing change is fixed in one place.

Second person, imperative, plain. Prefer "Do X" to "You should consider X". State consequences. Admit uncertainty: "Status unknown as of 2026-10-21."

**Narrate in the third person, never the first person singular.** Instructions address the reader ("Connect the lidar"). History and findings name the person: "Max flew Homebrew 05", not "I flew Homebrew 05"; "not verified", not "not verified by me". If it is not known who did something, use the passive voice ("a newer version was installed") rather than guess a name. Exceptions: the reader's own questions (FAQ headings, "Q:" lines), quoted prompts or messages in blockquotes, and UI labels. `tools/lint_pages.py` flags *I*, *me*, *my* and similar words everywhere else.

## Repository Conventions

- Directories and files: lowercase, hyphen-separated, ASCII, no spaces, no underscores (`arm-motor-subassembly-instructions.md`, `ground-robots/`). Downloads whose name comes from a vendor or tool (a firmware file) keep it.
- **Folders and `.md` files are named after their titles on the website.** The name is the kebab-case of the page title or nav label (`Lab Rules` → `lab-rules.md`). When you retitle a page, rename the file in the same commit.
- The directory tree mirrors the nav. A page lives in the folder named for its section.
- A manual PDF sits next to the page that cites it, and is linked with a bare filename (`[Go1 Manual](go1-manual.pdf)`).
- Internal files (this guide) live in `meta/`, never in `docs/`. Nothing in `docs/` should exist only for editors: everything there is published.
- Delete files that are no longer used, in the same commit that stops using them; git history keeps them. Raw or unprocessed media stays outside the repository until it is chosen and converted.
- Renaming a published page changes its URL. There are no redirects; old links are not maintained.
- Dependencies: `uv` with `pyproject.toml` and `uv.lock`; no `requirements.txt`. The site is built with Zensical, pinned to an exact version (see AGENTS.md before upgrading). `uv run zensical build --clean --strict` must end with `No issues found`, and `uv run python tools/check_build.py` must pass (it is the complete front-matter check).
- Commits: small and single-purpose, imperative subject with a `fix:`/`feat:`/`docs:`/`chore:`/`refactor:`/`build:`/`ci:` prefix. Committing to `main` is fine; pushing `main` publishes the site.

## Software Installs: One Hub

- **Software We Use** (`software/software-we-use.md`) is the only place that says which version the lab uses and what is lab-specific about installing a tool. Every piece of software named anywhere in the wiki has a row there.
- A page that introduces software adds a row (or checks that one exists), and documents only what is specific to *its* robot.
- Why: versions change, and one page is easy to update.

## Operating-System Tabs

Any step that differs by operating system uses content tabs, never separate headings and never a bullet that mentions another OS in passing.

- **Fixed labels and order, exactly:** `Linux / WSL`, `macOS`, `Windows`. The first tab is the one shown to a first-time visitor, so Linux is first on purpose (it is what the lab runs). Identical labels are what make the tab choice follow the reader from page to page (`content.tabs.link` is enabled).
- Steps that are the same everywhere stay **outside** the tabs. Only the differing step goes inside.
- Each tab follows the code-block rules.
- If a task works on only one OS, say so near the top and, where relevant, say why. Robot-side work (Jetson, lab computers) is Ubuntu only and needs no tabs.
- Prefer a tool that works on all three OSes over three different procedures.
- Syntax:

````markdown
=== "Linux / WSL"

    Install the tool:

    ```bash
    sudo apt install <tool>
    ```

=== "macOS"

    Install the tool:

    ```bash
    brew install <tool>
    ```

=== "Windows"

    Install the tool:

    ```powershell
    winget install <tool>
    ```
````
