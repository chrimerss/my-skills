# Slide components (copy-paste)

Reusable layouts adapted from a consulting-grade design system to the CU
Academic Simplicity palette. Elevation comes from a faint gold tint + a thin
border + rounded corners — never drop shadows. Gold is the single accent and
carries every emphasis moment; big numerals stay gray so they read at
distance. Keep to **one component per slide**, set `data-chapter`, and add
`.anim` to elements you want to rise/fade in.

## Contents
- Eyebrow + tag header
- Stat / metric callout (grid of numbers)
- Numbered insights (contributions / takeaways)
- Cards grid
- Bar ranking (animated)
- Quote
- Timeline / process

---

## Eyebrow + tag header
A small uppercase gold label top-left and an optional pill tag top-right —
orients the audience before the title.
```html
<section data-chapter="Results">
  <div style="display:flex; justify-content:space-between; align-items:center;">
    <div class="eyebrow anim">Field campaign · 2024</div>
    <span class="tag anim">Preliminary</span>
  </div>
  <h1 class="ruled anim">Basin-scale response</h1>
  <p class="anim">Body text…</p>
</section>
```

## Stat / metric callout
Giant numerals for the few numbers that matter. Numeral in gray, unit + label
in gold, a hairline-topped support line.
```html
<section data-chapter="Results">
  <h1 class="ruled anim">Headline numbers</h1>
  <div class="grid-3">
    <div class="stat anim card">
      <div class="num">0.87<span class="unit">NSE</span></div>
      <div class="stat-label">Calibration skill</div>
      <div class="stat-sub">14 USGS gauges, 2015–2024</div>
    </div>
    <div class="stat anim card">
      <div class="num">±30<span class="unit">min</span></div>
      <div class="stat-label">Peak timing error</div>
      <div class="stat-sub">Median across events</div>
    </div>
    <div class="stat anim card">
      <div class="num">100<span class="unit">m</span></div>
      <div class="stat-label">Grid resolution</div>
      <div class="stat-sub">Distributed routing</div>
    </div>
  </div>
</section>
```

## Numbered insights
Leading-zero counters (01 / 02 / 03) — ideal for contributions or takeaways.
```html
<section data-chapter="Contributions">
  <h1 class="ruled anim">Contributions</h1>
  <ol class="insights anim">
    <li><div><h3>Physically-based at scale</h3><p>Runs continental domains at 100 m without lumping.</p></div></li>
    <li><div><h3>Radar-forced</h3><p>Ingests MRMS QPE directly, no gauge interpolation.</p></div></li>
    <li><div><h3>Open + reproducible</h3><p>Code, forcing, and configs released with the paper.</p></div></li>
  </ol>
</section>
```

## Cards grid
Quiet tinted panels for grouping short blocks.
```html
<section data-chapter="Methods">
  <h1 class="ruled anim">Model components</h1>
  <div class="grid-2">
    <div class="card anim"><h3>Forcing</h3><p>MRMS radar QPE, hourly, 1 km.</p></div>
    <div class="card anim"><h3>Surface</h3><p>Green–Ampt infiltration; overland routing.</p></div>
    <div class="card anim"><h3>Channel</h3><p>Diffusive-wave routing on the NHD network.</p></div>
    <div class="card anim"><h3>Evaluation</h3><p>KGE against USGS 15-min discharge.</p></div>
  </div>
</section>
```

## Bar ranking (animated)
Set each fill width with `style="--val:NN%"`; bars grow from 0 when the slide
enters. Keep the accent single-color — don't rainbow the bars.
```html
<section data-chapter="Results">
  <h1 class="ruled anim">Skill by basin size</h1>
  <div class="bars anim">
    <div class="bar-row"><div>&lt; 100 km²</div><div class="bar-track"><div class="bar-fill" style="--val:64%"></div></div><div class="bar-val">0.64</div></div>
    <div class="bar-row"><div>100–1000 km²</div><div class="bar-track"><div class="bar-fill" style="--val:81%"></div></div><div class="bar-val">0.81</div></div>
    <div class="bar-row"><div>&gt; 1000 km²</div><div class="bar-track"><div class="bar-fill" style="--val:89%"></div></div><div class="bar-val">0.89</div></div>
  </div>
</section>
```

## Quote
An oversized faint gold quote glyph; big gray blockquote; gold attribution.
```html
<section data-chapter="Motivation">
  <div class="quote anim">
    <blockquote>Prediction in ungauged basins remains the central challenge of scientific hydrology.</blockquote>
    <div class="attr">— Sivapalan et al., 2003</div>
  </div>
</section>
```

## Timeline / process
Numbered nodes joined by a rail — for workflows or study design.
```html
<section data-chapter="Methods">
  <h1 class="ruled anim">Workflow</h1>
  <div class="timeline anim">
    <div class="tl-step"><div class="tl-num">1</div><h3>Force</h3><p>Radar QPE ingest</p></div>
    <div class="tl-step"><div class="tl-num">2</div><h3>Route</h3><p>Distributed model</p></div>
    <div class="tl-step"><div class="tl-num">3</div><h3>Calibrate</h3><p>Against gauges</p></div>
    <div class="tl-step"><div class="tl-num">4</div><h3>Validate</h3><p>Held-out events</p></div>
  </div>
</section>
```

## Notes on restraint
- These components add polish, but the academic default is still plain text
  slides. Reach for a stat callout or bars only when you actually have numbers
  worth enlarging.
- Don't stack two heavy components on one slide. White space is the look.
- Gold stays an accent: borders, labels, counters, bar fills, one glyph — not
  fields of color and never body text.
