# my-skills

Custom [Claude skills](https://docs.claude.com) authored by **Zhi Li**
(Flood Lab · CU Boulder). This repo backs up the skills so they can be
versioned, shared, and reinstalled.

## Skills in this repo

- **academic-slides** — Clean academic presentation decks (reveal.js) in the
  CU Boulder "Academic Simplicity" theme: white background, CU dark-gray
  titles, gold accents, Arial, 16:9 (1920×1080), departmental banner on every
  slide, and a chapter roadmap across the top. Includes a component kit (stat
  callouts, numbered insights, cards, animated bars, quotes, timelines) and a
  `new_deck.py` scaffolder.
- **research-grants** — Writing competitive research proposals (NSF, NIH, DOE,
  DARPA, NASA ROSES): agency formatting, review criteria, budgets, broader
  impacts, significance, and compliance.

## Separately versioned

- **nature-skills** — Maintained in its own repository at
  <https://github.com/chrimerss/nature-skills> (a fork of
  Yuan1z0825/nature-skills). It is intentionally excluded from this repo (see
  `.gitignore`) to preserve its own history and upstream credit.

## Using a skill

Each folder is a self-contained skill with a `SKILL.md` at its root. Point your
Claude skills directory at this repo, or copy an individual skill folder into
your skills location.
