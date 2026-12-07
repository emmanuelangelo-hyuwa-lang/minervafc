# Minerva FC

The club site for Minerva FC, Minerva University's football club: news, matches, squad, gallery, club story and how to join. Lives at **[minervafc.hyuwa.dev](https://minervafc.hyuwa.dev)**. The brand pack (logos, icons, print files) is a small section at [/brand/](https://minervafc.hyuwa.dev/brand/).

Prebuilt HTML, local fonts and vanilla JavaScript. The club and brand library share a masthead, search and footer.

## Running locally

```bash
python3 -m http.server 8000
# → http://localhost:8000
```

## Editing content

Edit matches, reports and squad data in `scripts/site.py`. Shared external links and navigation live in `scripts/layout.py`. Rebuild from the repository root:

```bash
python3 scripts/site.py     # club pages: index, news/, matches, squad, gallery, club, join
python3 scripts/build.py    # brand pack pages in brand/
```

- **New game:** add a row to `MATCHES`, a story to `NEWS`, and its photos to `media/photos/<date-place>/` (+ a 720px copy in `media/thumbs/`). Register the set in `SETS` and `media/manifest.json`.
- **Squad numbers / positions / headshots:** add `"num"`, `"pos"` or `"photo"` to a player in `SQUAD`.

## Structure

```
index.html, news.html, matches.html, squad.html, gallery.html, club.html, join.html
news/*.html             # match reports
css/site.css            # club site styles
js/site.js              # navigation, search, film selection, filters and photo viewer
js/search-index.json    # built from the club content by scripts/site.py
media/photos, thumbs    # web-sized photos (metadata stripped)
media/video             # matchday clips + poster frames
brand/                  # brand pack pages (css/brand.css, js/brand.js)
pack/                   # logo, icon and print files + zips
scripts/                # generators for both
```

Minerva FC is a Student Initiative at Minerva University, not the university's official team.
