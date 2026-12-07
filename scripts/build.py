#!/usr/bin/env python3
"""Writes the brand pack pages (brand/*.html) from the files in pack/.

The site itself has no build step: this only exists so that adding a file to
pack/ does not mean hand-editing forty cards. Run it from the repo root:

    python3 scripts/build.py
"""
from pathlib import Path

from layout import footer, header
from html import escape

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "pack"

VARIANTS = [
    # slug, label, tile, note
    ("black", "Black", "light", "Primary · on white"),
    ("white", "White", "dark", "Primary · on black"),
    ("green", "Green", "light", "Merchandise · on white"),
    ("gold", "Gold", "dark", "Merchandise · on black"),
    ("gold-on-green", "Gold on green", "green", "Merchandise · with ground"),
    ("white-on-black", "White on black", "black", "Primary · with ground"),
]

LOCKUPS = [
    ("mark", "The mark", "Athena, in profile. Helmet, laurel and spear in a single even-odd path on a 1000-unit grid."),
    ("horizontal", "Horizontal lockup", "Mark and wordmark side by side. For headers, kit sponsors, email signatures and wide spaces."),
    ("stacked", "Stacked lockup", "Wordmark set under the mark. For square spaces, social posts, posters and merchandise."),
]

ICONS = [
    ("favicon-16.png", "Favicon", 16),
    ("favicon-32.png", "Favicon", 32),
    ("favicon-48.png", "Favicon", 48),
    ("favicon-64.png", "Favicon", 64),
    ("apple-touch-icon-180.png", "Apple touch icon", 180),
    ("app-icon-512.png", "App icon", 512),
    ("app-icon-1024.png", "App icon", 1024),
    ("app-icon-gold-on-green-1024.png", "App icon · gold on green", 1024),
    ("social-avatar-1080.png", "Social avatar", 1080),
    ("social-avatar-green-1080.png", "Social avatar · green", 1080),
]

PRINT = [
    ("brand-guidelines", "Brand guidelines", "Logo, colour, type and usage rules for the club's identity. Landscape, A4 or Letter.", "8 pages"),
    ("print-sheet", "Print sheet", "Business cards, front and back, plus a sheet of 3 in round stickers. Edit names before printing.", "3 pages"),
    ("poster-a3", "Poster", "The mark, full bleed on black. Sized for A3, 297 × 420 mm.", "1 page"),
]

COLOURS = [
    ("Minerva Black", "#0A0A0A", "10 10 10", "0 0 0 96", "Primary"),
    ("White", "#FFFFFF", "255 255 255", "0 0 0 0", "Primary"),
    ("Deep Minerva Green", "#0B3D2E", "11 61 46", "82 0 25 76", "Merchandise"),
    ("Antique Gold", "#B89B5E", "184 155 94", "0 16 49 28", "Merchandise, on green or black"),
]

NOTES = [
    ("Print with outlined type", "The SVG lockups use live text. Install Archivo, or outline the text in Illustrator (Type → Create Outlines), before sending files to a printer."),
    ("Mind the small sizes", "Below 32 px the face detail closes up. For favicons, use the files in 02 Icons."),
    ("Embroidery", "Under 25 mm, ask for a hand-simplified small mark before stitching."),
    ("Always capitals", "The wordmark is Archivo SemiBold, tracked +320, and is never set in lower case."),
]


def size(path: Path) -> str:
    b = path.stat().st_size
    if b < 1024:
        return f"{b} B"
    if b < 1024 * 1024:
        return f"{round(b / 1024)} KB"
    return f"{b / 1024 / 1024:.1f} MB"


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def dl(path: Path, label: str, extra: str = "") -> str:
    return (
        f'<a class="dl{extra}" href="{rel(path)}" download title="{escape(path.name)} · {size(path)}">'
        f'<i aria-hidden="true">↓</i>{label}</a>'
    )


def logo_card(kind: str, slug: str, label: str, tile: str, note: str) -> str:
    svg = PACK / "logo/svg" / kind / f"minerva-{kind}-{slug}.svg"
    if kind == "mark":
        preview = rel(svg)
        # "white-*" would also catch "white-on-black-*", so match the size exactly
        pngs = sorted(
            (p for p in (PACK / "logo/png/mark").glob(f"minerva-mark-{slug}-*.png")
             if p.stem.removeprefix(f"minerva-mark-{slug}-").isdigit()),
            key=lambda p: int(p.stem.rsplit("-", 1)[1]),
        )
        sizes = "".join(
            f'<a href="{rel(p)}" download title="{p.name} · {size(p)}">{p.stem.rsplit("-", 1)[1]}</a>' for p in pngs
        )
        links = [dl(svg, "SVG"), f'<span class="seg"><em>PNG</em>{sizes}</span>']
    else:
        png = PACK / "logo/png" / kind / f"minerva-{kind}-{slug}.png"
        # lockup SVGs set the wordmark in live text, which an <img> cannot load a
        # webfont for, so previews use the rasterised PNG
        preview = f"thumbs/{kind}/{png.name}"
        links = [dl(svg, "SVG"), dl(png, "PNG", " dl--quiet")]
    name = f"Minerva FC · {LOCKUPS_BY[kind]} · {label}"
    return f"""
          <article class="asset glass-soft card-spot reveal">
            <button class="asset__tile asset__tile--{tile} asset__tile--{kind}" type="button" data-view="{preview}" data-name="{escape(name)}" data-tile="{tile}" aria-label="Preview {escape(name)}">
              <img src="{preview}" alt="" loading="lazy" decoding="async" />
            </button>
            <div class="asset__body">
              <div class="asset__head">
                <h3>{label}</h3>
                <span class="asset__note">{note}</span>
              </div>
              <div class="asset__dl">{''.join(links)}</div>
            </div>
          </article>"""


LOCKUPS_BY = {"mark": "Mark", "horizontal": "Horizontal", "stacked": "Stacked"}


def logo_section(i: int, kind: str, title: str, blurb: str) -> str:
    cards = "".join(logo_card(kind, *v) for v in VARIANTS)
    head, _, tail = title.partition(" ")
    return f"""
        <section class="lib__group" id="{kind}" data-spy>
          <div class="lib__head">
            <p class="section__eyebrow mono">01.{i} · Logo</p>
            <h2 class="lib__title">{head} <em class="serif">{tail}</em></h2>
            <p class="section__sub">{blurb}</p>
          </div>
          <div class="assets assets--{kind}">{cards}
          </div>
        </section>"""


def icon_card(file: str, label: str, px: int) -> str:
    p = PACK / "icons" / file
    shown = min(px, 132)
    name = f"{label} · {px} × {px}"
    return f"""
          <article class="icon glass-soft card-spot reveal">
            <button class="icon__tile" type="button" data-view="{rel(p)}" data-name="{escape(name)}" data-tile="dark" aria-label="Preview {escape(name)}">
              <img src="{rel(p)}" alt="" width="{shown}" height="{shown}" loading="lazy" decoding="async"{' class="icon__img--pixel"' if px <= 64 else ''} />
            </button>
            <div class="icon__body">
              <div>
                <h3>{label}</h3>
                <span class="mono">{px} × {px}</span>
              </div>
              {dl(p, "PNG")}
            </div>
          </article>"""


def print_card(slug: str, title: str, blurb: str, pages: str) -> str:
    pdf = PACK / "print" / f"minerva-fc-{slug}.pdf"
    thumb = f"thumbs/print/{slug}.png"
    return f"""
          <article class="doc glass-soft card-spot reveal">
            <button class="doc__tile doc__tile--{slug}" type="button" data-view="{thumb}" data-name="{escape(title)}" data-tile="dark" aria-label="Preview {escape(title)}">
              <img src="{thumb}" alt="" loading="lazy" decoding="async" />
            </button>
            <div class="doc__body">
              <p class="doc__meta mono">PDF · {pages} · {size(pdf)}</p>
              <h3>{title}</h3>
              <p>{blurb}</p>
              <div class="asset__dl">
                {dl(pdf, "PDF")}
                <a class="dl dl--quiet" href="pack/print/{slug}.html" target="_blank" rel="noopener"><i aria-hidden="true">↗</i>Open live</a>
              </div>
            </div>
          </article>"""


def colour_card(name: str, hexv: str, rgb: str, cmyk: str, use: str) -> str:
    light = hexv in ("#FFFFFF",)
    rows = "".join(
        f'<button class="swatch__row" type="button" data-copy="{v}"><span>{k}</span><b class="mono">{v}</b></button>'
        for k, v in (("HEX", hexv), ("RGB", rgb), ("CMYK", cmyk))
    )
    return f"""
          <article class="swatch glass-soft reveal">
            <button class="swatch__chip{' swatch__chip--light' if light else ''}" type="button" style="--c:{hexv}" data-copy="{hexv}" aria-label="Copy {hexv}">
              <span class="mono">{hexv}</span>
            </button>
            <div class="swatch__body">
              <h3>{name}</h3>
              <p>{use}</p>
              <div class="swatch__rows">{rows}</div>
            </div>
          </article>"""


# ---------------------------------------------------------------------------
# pages
# ---------------------------------------------------------------------------
PAGES = [
    # file, nav label, title, eyebrow, heading, sub
    ("logo.html", "Logo", "Logo", "01 · Logo",
     'The <em class="serif">logo</em>',
     "Three lockups in six colourways. SVG masters for print and signage, transparent PNGs for everything else."),
    ("icons.html", "Icons", "Icons", "02 · Icons",
     'Icons, <em class="serif">at every size</em>',
     "Hand-tuned for small screens. Below 32 px use these, never the full mark. Tiles show each file at actual size, up to 132 px."),
    ("print.html", "Print", "Print", "03 · Print",
     'Print, <em class="serif">ready to go</em>',
     "Download the PDF, or open the live page and print it yourself (Print → Save as PDF) to match your paper."),
    ("colour.html", "Colour", "Colour", "04 · Colour",
     'Four colours, <em class="serif">no more</em>',
     "Black and white carry the identity. Green and gold are for merchandise. Click any value to copy it."),
    ("type.html", "Type", "Type & usage", "05 · Type",
     'One typeface, <em class="serif">set wide</em>',
     "The wordmark is Archivo SemiBold, in capitals, tracked +320. Read the usage notes before anything goes to a printer."),
]


def nav(current: str) -> str:
    return "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == current else ""}>{label}</a>'
        for f, label, *_ in PAGES
    )


def directory(current: str, counts: dict, bundles: str) -> str:
    def item(href, label, count=None, active=False, sub=""):
        cls = ' class="is-active"' if active else ""
        b = f"<b>{count}</b>" if count is not None else ""
        return f'<li><a href="{href}"{cls}><span>{label}</span>{b}</a>{sub}</li>'

    on_logo = current == "logo.html"
    # on the logo page the children are in-page anchors the scroll spy lights up
    logo_kids = "<ol>" + "".join(
        f'<li><a href="logo.html#{k}" data-spy-link="{k}"{" class=\"is-active\"" if on_logo and k == "mark" else ""}>'
        f"<span>{k}</span><b>{counts[k]}</b></a></li>"
        for k in ("mark", "horizontal", "stacked")
    ) + "</ol>"
    tree = (
        item("index.html", "overview", active=current == "index.html")
        + item("logo.html", "01 logo/", active=False, sub=logo_kids)
        + item("icons.html", "02 icons/", counts["icons"], current == "icons.html")
        + item("print.html", "03 print/", counts["print"], current == "print.html")
        + item("colour.html", "04 colour", 4, current == "colour.html")
        + item("type.html", "05 type &amp; usage", None, current == "type.html")
    )
    return f"""
        <aside class="dir" aria-label="Directory">
          <details class="dir__box glass-soft" open id="dir">
            <summary class="dir__summary mono"><span>minerva-fc/</span><i aria-hidden="true">+</i></summary>
            <ol class="dir__tree mono">{tree}</ol>
            <div class="dir__bundles">
              <p class="mono">Bundles</p>
              <ul>{bundles}</ul>
            </div>
          </details>
        </aside>"""


def pager(i: int) -> str:
    prev = ("index.html", "Overview") if i == 0 else (PAGES[i - 1][0], PAGES[i - 1][2])
    nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
    out = f"""
            <a href="{prev[0]}" class="pager__link pager__link--prev glass-soft card-spot">
              <span class="pager__label mono">Previous</span>
              <span class="pager__title"><i aria-hidden="true">←</i> {prev[1]}</span>
            </a>"""
    if nxt:
        out += f"""
            <a href="{nxt[0]}" class="pager__link pager__link--next glass-soft card-spot">
              <span class="pager__label mono">Next</span>
              <span class="pager__title">{nxt[2]} <i aria-hidden="true">→</i></span>
            </a>"""
    return f'<nav class="pager" aria-label="Page navigation">{out}\n          </nav>'


def type_block() -> str:
    notes = "".join(
        f'<li class="note reveal"><span class="mono">{i + 1:02d}</span><div><h4>{t}</h4><p>{escape(d)}</p></div></li>'
        for i, (t, d) in enumerate(NOTES)
    )
    return f"""
          <section class="lib__group">
            <article class="type glass-soft reveal">
              <p class="type__specimen">MINERVA FC</p>
              <div class="type__foot">
                <dl class="type__spec mono">
                  <div><dt>Family</dt><dd>Archivo</dd></div>
                  <div><dt>Weight</dt><dd>SemiBold 600</dd></div>
                  <div><dt>Tracking</dt><dd>+320</dd></div>
                  <div><dt>Case</dt><dd>Capitals only</dd></div>
                </dl>
                <a class="dl" href="https://fonts.google.com/specimen/Archivo" target="_blank" rel="noopener"><i aria-hidden="true">↗</i>Google Fonts · free</a>
              </div>
              <p class="type__glyphs" aria-hidden="true">ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789</p>
            </article>
          </section>

          <section class="lib__group" id="usage">
            <div class="lib__head">
              <p class="section__eyebrow mono">Usage</p>
              <h2 class="lib__title">Before you <em class="serif">print it</em></h2>
            </div>
            <ol class="notes">{notes}
            </ol>
          </section>"""


def overview(counts: dict, zip_all: Path) -> str:
    cards = [
        ("logo.html", "01", "Logo", f"Mark, horizontal and stacked lockups in six colourways. {counts['mark'] + counts['horizontal'] + counts['stacked']} files, SVG and PNG.", "pack/logo/svg/mark/minerva-mark-white.svg", "dark"),
        ("icons.html", "02", "Icons", f"Favicons, touch and app icons, social avatars. {counts['icons']} sizes, 16 to 1080 px.", "pack/icons/app-icon-gold-on-green-1024.png", "dark"),
        ("print.html", "03", "Print", "Brand guidelines, business cards, stickers and an A3 poster, as PDF or live pages.", "thumbs/print/poster-a3.png", "dark"),
        ("colour.html", "04", "Colour", "Minerva Black, White, Deep Minerva Green and Antique Gold, in HEX, RGB and CMYK.", None, "swatch"),
        ("type.html", "05", "Type &amp; usage", "Archivo SemiBold, tracked +320, always capitals. Plus the rules for printing.", None, "type"),
    ]
    out = []
    for href, idx, title, blurb, img, kind in cards:
        if kind == "swatch":
            art = '<div class="tour__swatches">' + "".join(f'<i style="--c:{c[1]}"></i>' for c in COLOURS) + "</div>"
        elif kind == "type":
            art = '<p class="tour__type">MINERVA FC</p>'
        else:
            art = f'<img src="{img}" alt="" loading="lazy" decoding="async" />'
        out.append(f"""
          <a class="tour__card glass-soft card-spot reveal" href="{href}">
            <div class="tour__art tour__art--{kind}">{art}</div>
            <div class="tour__body">
              <span class="tour__idx mono">{idx}</span>
              <h3>{title}</h3>
              <p>{blurb}</p>
              <span class="tour__go mono">Open <i aria-hidden="true">→</i></span>
            </div>
          </a>""")
    return f"""
      <section class="tour frame block">
        <div class="lib__head">
          <h2 class="lib__title">Asset catalogue</h2>
          <p class="section__sub">Pick a folder to preview and download files one by one, or take the lot in a single zip ({size(zip_all)}).</p>
        </div>
        <div class="tour__grid">{''.join(out)}
        </div>
      </section>"""


def main() -> None:
    counts = {k: len(list((PACK / "logo/svg" / k).glob("*.svg"))) for k in ("mark", "horizontal", "stacked")}
    counts |= {"icons": len(ICONS), "print": len(PRINT)}
    zips = PACK / "zip"
    zip_all = zips / "minerva-fc-brand-pack.zip"
    bundles = "".join(
        f'<li><a href="{rel(zips / f)}" download><span>{label}</span><b class="mono">{size(zips / f)}</b></a></li>'
        for f, label in [
            ("minerva-fc-logos-svg.zip", "All logos · SVG"),
            ("minerva-fc-logos-png.zip", "All logos · PNG"),
            ("minerva-fc-icons.zip", "All icons"),
            ("minerva-fc-print-pdf.zip", "Print · PDF"),
        ]
    )
    shell = (ROOT / "scripts/shell.html").read_text()

    def page(file, title, nav_current, main_html):
        html = (
            shell.replace("{{TITLE}}", title)
            .replace("{{HEADER}}", header("../", "brand/"))
            .replace("{{FOOTER}}", footer("../"))
            .replace("{{CANONICAL}}", "brand/" + ("" if file == "index.html" else file))
            .replace("{{NAV}}", nav(nav_current))
            .replace("{{MAIN}}", main_html)
            .replace("{{ZIP_ALL}}", rel(zip_all))
            .replace("{{ZIP_ALL_SIZE}}", size(zip_all))
            .replace("{{README}}", rel(PACK / "README.md"))
        )
        # pages live in brand/, while pack/, thumbs/, css/ and js/ stay at the root
        for attr in ("src", "href", "data-view"):
            for folder in ("pack/", "thumbs/", "css/", "js/", "media/"):
                html = html.replace(f'{attr}="{folder}', f'{attr}="../{folder}')
        (ROOT / "brand").mkdir(exist_ok=True)
        (ROOT / "brand" / file).write_text(html)
        print("wrote", file)

    hero = (ROOT / "scripts/hero.html").read_text()
    page("index.html", "Minerva FC · Brand Pack", "", hero.replace("{{ZIP_ALL}}", rel(zip_all)) + overview(counts, zip_all))

    bodies = {
        "logo.html": "".join(logo_section(i + 1, *l) for i, l in enumerate(LOCKUPS)),
        "icons.html": f'<div class="icons">{"".join(icon_card(*i) for i in ICONS)}\n          </div>',
        "print.html": f'<div class="docs">{"".join(print_card(*p) for p in PRINT)}\n          </div>',
        "colour.html": f'<div class="swatches">{"".join(colour_card(*c) for c in COLOURS)}\n          </div>',
        "type.html": type_block(),
    }
    for i, (file, _, title, eyebrow, heading, sub) in enumerate(PAGES):
        main_html = f"""
      <section class="section-intro frame">
        <p class="section__eyebrow mono reveal">{eyebrow}</p>
        <h1 class="page-head__title reveal">{heading}</h1>
        <p class="section__sub reveal">{sub}</p>
      </section>

      <div class="lib frame">{directory(file, counts, bundles)}

        <div class="lib__main">
          {bodies[file]}
          {pager(i)}
        </div>
      </div>"""
        page(file, f"{title} · Minerva FC Brand Pack", file, main_html)


if __name__ == "__main__":
    main()
