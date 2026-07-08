---
name: academic-slides
description: >-
  Create clean, academic presentation slides for CU Boulder (Civil,
  Environmental & Architectural Engineering / Flood Lab / INSTAAR) as a
  reveal.js HTML deck. Use this whenever the user wants slides, a talk, a
  seminar/lecture/defense/conference deck, a "presentation," or asks to turn
  a paper, results, or notes into slides — even if they don't say "reveal.js."
  Applies the Academic Simplicity theme: white background, CU dark-gray
  titles, CU gold subheadings, black body text, Arial, 16:9 (1920x1080), with
  the CU/Flood Lab/INSTAAR banner on every slide and a chapter label on top.
  Prefer this over ad-hoc HTML or generic slide styling for any CU Boulder
  academic presentation.
---

# Academic Slides (CU Boulder — Academic Simplicity)

Build reveal.js HTML decks that look like a careful academic talk: lots of
white space, one idea per slide, a strong but quiet type hierarchy in CU
colors, the departmental banner anchored at the bottom of every slide, and
the current chapter labeled across the top. The goal is restraint — the
design should recede so the content leads.

## What you produce

A single self-contained `.html` file (theme CSS inlined, banner embedded as
base64) that opens in any browser and presents full-screen. reveal.js loads
from CDN, so keep a connection when presenting.

## Slide format — non-negotiable specs

- **Aspect ratio:** 16:9.
- **Canvas size:** 1920 × 1080 px, i.e. **13.33 × 7.5 inches** at 96 dpi.
  This is set in `Reveal.initialize({ width: 1920, height: 1080 })`; do not
  change it. reveal scales the canvas to fit any screen automatically.
- **Background:** pure white `#FFFFFF` on every slide.
- **Font:** Arial (fallback Helvetica, sans-serif) everywhere.

### Type hierarchy (the whole visual language)

| Level | Role | Color | Min size | Element |
|------|------|-------|----------|---------|
| 1 | Titles | CU Dark Gray `#565A5C` | **40 pt** (54 px) | `<h1>` |
| 2 | Subheadings | CU Gold `#CFB87C` | 30 pt (40 px) | `<h2>` |
| 3 | Body text | Black `#000000` | **24 pt** (32 px) | `<p>`, `<li>` |

24 pt is a **floor**, not a target — if text feels cramped, cut words, don't
shrink type. Gold is an accent for structure (subheads, rules, links), never
for body text; it is low-contrast on white and unreadable in long runs.

### Every-slide chrome

- **Banner (bottom):** the CU Boulder / CEAE / Flood Lab / INSTAAR banner,
  full width, on every slide including the title. It sits in a fixed
  ~96 px strip and preserves its own aspect ratio (`object-fit: contain`).
- **Roadmap (top):** a horizontal chapter stepper — a "you are here" progress
  bar. It lists the deck's chapters as numbered steps, marks completed
  chapters in gold, highlights the current one, and fills a gold rail up to
  your position. It is **built automatically** from the distinct
  `data-chapter` values across your slides (in order) and updates on every
  slide change. It hides on the title slide. You don't hand-write it — you
  just tag each slide with `data-chapter="…"`.

### Chapters drive the roadmap

Set `data-chapter="Introduction"` (etc.) on every content slide and section
divider. Reuse the same string across consecutive slides that belong to the
same chapter. The set of distinct values, in first-appearance order, becomes
the roadmap steps. Keep chapters to ~3–6 — a roadmap with ten tiny steps
stops being a roadmap. Good chapter sets read like a talk's spine, e.g.
*Motivation · Methods · Results · Implications*.

### Motion — calm, staggered entrances

Add class `anim` to elements that should rise-and-fade in when their slide
becomes active; they stagger top-to-bottom so the eye reads in order. Put
`anim` on a `<ul>`/`<ol>` to reveal its bullets one at a time. Variants:
`anim-left` (slide in from the left, good for a text column), `anim-scale`
(gentle zoom, good for a figure), `anim-blur` (soft focus-in). Slide-to-slide
transitions are a quiet `fade`. This is deliberately understated — the
easing (`ease-out-expo`) gives a soft settle, not a bounce. Reduced-motion
users get no animation automatically. Don't animate every element on every
slide; reserve motion for the one or two things you want the eye to land on.

## How to build a deck

1. **Gather the content first.** Draft the talk's outline and the text/figures
   for each slide before touching the template. Slides are for one idea each —
   plan the sequence, then render.
2. **Author the slides** as reveal.js `<section>` blocks (see *Slide recipes*).
   Put them in a fragment file, e.g. `slides.html`.
3. **Build the file** with the bundled script — it inlines the theme and
   embeds the banner so the output is one portable file:
   ```bash
   python3 scripts/new_deck.py --title "Talk Title" \
       --out ~/Desktop/talk.html --content slides.html
   ```
   Omit `--content` to get a fully worked example deck you can edit by hand.
4. **Preview** by opening the `.html` in a browser. Arrow keys navigate;
   press `S` for speaker notes, `F` for fullscreen, `O` for overview.

If you would rather write the whole HTML directly instead of using the
script, read `assets/template.html` and reproduce its structure: inline
`assets/theme.css` in a `<style>` block, embed the banner as a base64 data
URI (or reference `assets/banner.png` and ship the assets folder alongside),
and keep the `Reveal.initialize` + chapter-sync script intact.

## Slide recipes

Set `data-chapter="…"` on every content slide so the top label tracks the
talk's structure. Reuse the same chapter string across consecutive slides.

**Title slide** (no chapter bar, centered):
```html
<section class="title-slide">
  <h1>Rainfall–Runoff Response in Urban Catchments</h1>
  <h2>AGU Fall Meeting 2026</h2>
  <p class="meta">Zhi Li<br>Flood Lab · CU Boulder · Dec 2026</p>
</section>
```

**Section divider** (announces a new chapter):
```html
<section class="section-divider" data-chapter="Methods">
  <div class="kicker">Part 2</div>
  <h1>Methods</h1>
</section>
```

**Standard content slide:**
```html
<section data-chapter="Methods">
  <h1 class="ruled">Model setup</h1>
  <ul>
    <li>Distributed hydrologic model at 100 m resolution.</li>
    <li>Forcing from <strong>MRMS</strong> radar QPE, 2015–2024.</li>
    <li>Calibrated against 14 USGS gauges.</li>
  </ul>
</section>
```
`class="ruled"` on an `<h1>` adds a short gold underline — a tidy academic cue.

**Two columns / text + figure:**
```html
<section data-chapter="Results">
  <h1 class="ruled">Peak-flow bias</h1>
  <div class="cols">
    <div>
      <h2>Finding</h2>
      <p>The model reproduces timing within ±30 min.</p>
    </div>
    <div>
      <figure>
        <img src="figures/hydrograph.png" alt="Observed vs modeled hydrograph">
        <figcaption>Figure 2. Observed (black) vs modeled (gold).</figcaption>
      </figure>
    </div>
  </div>
  <div class="source">Source: Li et al., WRR (in review)</div>
</section>
```
(When embedding external figures, either keep them next to the HTML or, for a
truly single-file deck, base64-embed them the same way as the banner.)

**Table** — use `<table>`; the theme styles a gold header rule and light rows.

### Richer layouts — the component kit

For slides that need more than text — headline numbers, contributions, a
workflow, a ranked result — use the bundled components in
`references/components.md`: **stat/metric callouts** (giant gray numerals with
gold labels), **numbered insights** (01/02/03 counters), **cards grids**,
**animated bar rankings**, **quote** slides, and **timeline/process** rows,
plus an **eyebrow + tag** header device. Read that file and copy the snippet
you need. These are adapted from a consulting-grade design system but tuned to
academic restraint: elevation is a faint gold tint + thin border + rounded
corners (never drop shadows), gold stays a single accent, and big numbers stay
gray so they read from the back of the room. Reach for a component only when
the content earns it — the default is still a clean text slide.

## Aesthetic guardrails — maintain academic simplicity

These are the habits that keep a deck looking considered rather than busy.
Explain-to-yourself the reason before breaking any of them.

- **One idea per slide.** If a slide has two arguments, split it. Empty space
  is not wasted space; it signals confidence and aids reading from the back
  of a room.
- **Few words.** Aim for ≤ 6 bullets and ≤ ~12 words per bullet. Slides
  support the speaker; they are not the paper. Prefer phrases to sentences.
- **Three colors, used for meaning.** Gray = titles, gold = structure/accents,
  black = content. Don't introduce new accent colors; if you need to
  distinguish data series, use gold + gray + neutral tints, or grayscale.
- **One idea, one weight.** Bold (which renders in CU gray) marks the single
  key term in a line — not whole sentences. Avoid italics except for Latin,
  species, or genuine emphasis.
- **Type stays at spec.** Never drop below 40 pt titles or 24 pt body to fit
  more in. Cut content instead.
- **Figures breathe.** One dominant figure per slide, centered, with a short
  gray caption. Strip chartjunk; label axes; keep figure fonts legible from
  distance.
- **Alignment and rhythm.** Left-align body text; keep the same top margin on
  every content slide so titles don't jump between slides.
- **Quiet motion.** Fade transitions only. No spins, zooms, or fly-ins.
- **Don't crowd the chrome.** Keep the bottom ~96 px (banner) and top ~70 px
  (chapter bar) clear of content — the theme padding already handles this, so
  don't add elements that overlap them.

## Files in this skill

- `assets/theme.css` — the Academic Simplicity theme (colors, type, layout,
  banner + chapter chrome). Single source of truth for styling.
- `assets/template.html` — the reveal.js skeleton with placeholders and
  worked example slides; also the reference if authoring HTML by hand.
- `assets/banner.png` — the CU / CEAE / Flood Lab / INSTAAR banner
  (2556 × 146). Replace this file to rebrand; the layout adapts to its
  aspect ratio.
- `scripts/new_deck.py` — scaffolds a self-contained deck (inlines theme,
  embeds banner, optional `--content` slide injection).
- `references/components.md` — copy-paste snippets for the richer layouts
  (stat callouts, numbered insights, cards, animated bars, quote, timeline).
  Read it when a slide needs more than plain text.
