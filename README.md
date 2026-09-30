# Minerva FC · Brand Pack

The club's brand pack as a site: every logo, icon and print file, previewed in place and downloadable one by one or as a bundle. Lives at **[minervafc.hyuwa.dev](https://minervafc.hyuwa.dev)**.

Same approach as [hyuwa.dev](https://www.hyuwa.dev): plain HTML, one stylesheet, one vanilla JS file, no framework.

## Running locally

```bash
python3 -m http.server 8000
# → http://localhost:8000
```

## Structure

```
*.html                  # generated: overview, logo, icons, print, colour, type
css/style.css           # glass, grain, monochrome + Antique Gold on interaction
js/main.js              # nav, directory scroll spy, preview viewer, copy, toasts
pack/logo/{svg,png}/    # mark, horizontal, stacked × 6 colourways
pack/icons/             # favicons, touch icon, app icons, social avatars
pack/print/             # brand guidelines, print sheet, A3 poster (live HTML + PDF)
pack/zip/               # bundles, plus the full pack
thumbs/                 # lightweight previews for the lockups and print docs
scripts/build.py        # rewrites index.html from what is in pack/
```

## Adding or changing files

Drop the file into `pack/`, add it to the lists at the top of `scripts/build.py` if it is a new kind of thing, then run `python3 scripts/build.py`. Shared chrome (head, nav, footer) lives in `scripts/shell.html`, the overview hero in `scripts/hero.html`.
