#!/usr/bin/env python3
"""
new_deck.py — scaffold a CU Boulder "Academic Simplicity" reveal.js deck.

Produces ONE self-contained .html file: the theme CSS is inlined and the
banner PNG is embedded as a base64 data URI, so the deck opens anywhere
(email it, drop it on a USB stick, present offline) with no loose assets.
reveal.js itself still loads from CDN, so keep a network connection when
presenting, or vendor reveal locally if you need full offline support.

Usage:
    python3 scripts/new_deck.py --title "My Talk" --out ~/Desktop/mytalk.html
    python3 scripts/new_deck.py --title "My Talk" --out deck.html \
        --content slides.html   # inject your own <section> slides

--content, if given, is an HTML fragment of <section>...</section> blocks
that replaces the example slides (everything between the SLIDES markers).
"""
import argparse, base64, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True, help="Deck title (title slide + <title>)")
    ap.add_argument("--out", required=True, help="Output .html path")
    ap.add_argument("--content", help="Optional HTML fragment of <section> slides to inject")
    ap.add_argument("--banner", default=str(ASSETS / "banner.png"), help="Banner image path")
    ap.add_argument("--template", default=str(ASSETS / "template.html"))
    ap.add_argument("--theme", default=str(ASSETS / "theme.css"))
    args = ap.parse_args()

    template = Path(args.template).read_text(encoding="utf-8")
    theme = Path(args.theme).read_text(encoding="utf-8")

    banner_bytes = Path(args.banner).read_bytes()
    ext = Path(args.banner).suffix.lstrip(".").lower() or "png"
    mime = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
            "svg": "image/svg+xml"}.get(ext, "image/png")
    data_uri = f"data:{mime};base64," + base64.b64encode(banner_bytes).decode("ascii")

    html = (template
            .replace("__THEME_CSS__", theme)
            .replace("__BANNER_SRC__", data_uri)
            .replace("__TITLE__", args.title))

    if args.content:
        frag = Path(args.content).read_text(encoding="utf-8")
        # Replace only the slides between the SLIDES:START / SLIDES:END markers,
        # leaving the roadmap + banner chrome (which live inside .slides) intact.
        start, end = "<!-- SLIDES:START", "<!-- SLIDES:END -->"
        pattern = re.compile(re.escape(start) + r".*?-->(.*?)" + re.escape(end), re.DOTALL)
        if not pattern.search(html):
            sys.exit("ERROR: SLIDES markers not found in template.")
        html = pattern.sub(
            lambda m: start + "  (content injected) -->\n" + frag + "\n      " + end,
            html, count=1)

    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out}  ({out.stat().st_size/1024:.0f} KB, self-contained)")

if __name__ == "__main__":
    sys.exit(main())
