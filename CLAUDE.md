# Engram

Brain-computer interface papers I read, one drawing each. The repository is public: everything committed here is published.

## Layout

- One folder per paper, `YYYY/YYYY-author-slug/`: the paper's year, its first author's last name and a short slug of its title, e.g. `2011/2011-mcfarland-bci-communication/`.
- In each folder:
  - `<folder>.excalidraw.svg`: the drawing, exported from Excalidraw with Background and Embed scene on and Dark mode off, at 2× scale. It's the file I edit.
  - `<folder>-dark.svg`: its dark copy, written by `python3 make-dark.py`. Never edit it by hand.
  - `README.md`: the paper's title as the heading, its DOI as a link, and the drawing in a `<picture>` that shows the dark copy to dark-theme viewers. Copy an existing paper's README.
- The root `README.md` lists every paper, newest first, one line each: `- YYYY-MM-DD [Title](YYYY/folder)`, dated the day the paper was added.

## Committing

- Commit only when I ask.
- `.githooks/pre-commit` runs the check below on what's staged, through `claude -p`, and blocks the commit if anything fails. Turn it on once per clone: `git config core.hooksPath .githooks`.
- Never bypass it with `--no-verify`. When it fails, fix what it found, re-stage and commit again.

## Before every commit

Nothing below may be published:

- Personal details of anyone but the paper's authors: names, email addresses, phone numbers, addresses, account handles, employers, health or family matters. My name and GitHub handle are fine; my email, phone number, location, health, family, finances, and anything from my journal or daily notes are not.
- Secrets: API keys, tokens, passwords, private keys.
- Private links: Excalidraw+ workspace or share links, localhost or internal addresses, links carrying tokens or session IDs.
- Copied material: figures or tables traced from the paper, its abstract, or quotes longer than a sentence.
- Hidden content: text, links or data in a drawing's embedded scene that the drawing doesn't show, and embedded images, which the check can't read.
- A mismatched citation: the README's title and DOI must match the drawing's.
- A stale dark copy: every staged `.excalidraw.svg` needs its `-dark.svg` regenerated and staged.
