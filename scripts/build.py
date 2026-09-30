#!/usr/bin/env python3
"""Writes index.html from the files in pack/.

The site itself has no build step: this only exists so that adding a file to
pack/ does not mean hand-editing forty cards. Run it from the repo root:

    python3 scripts/build.py
"""
from pathlib import Path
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


def main() -> None:
    counts = {
        k: len(list((PACK / "logo/svg" / k).glob("*.svg"))) for k in ("mark", "horizontal", "stacked")
    }
    zips = PACK / "zip"
    everything = zips / "minerva-fc-brand-pack.zip"
    bundles = [
        ("minerva-fc-logos-svg.zip", "All logos · SVG"),
        ("minerva-fc-logos-png.zip", "All logos · PNG"),
        ("minerva-fc-icons.zip", "All icons"),
        ("minerva-fc-print-pdf.zip", "Print · PDF"),
    ]
    bundle_links = "".join(
        f'<li><a href="{rel(zips / f)}" download><span>{label}</span><b class="mono">{size(zips / f)}</b></a></li>'
        for f, label in bundles
    )
    tpl = (ROOT / "scripts/index.template.html").read_text()
    out = (
        tpl.replace("{{ZIP_ALL}}", rel(everything))
        .replace("{{ZIP_ALL_SIZE}}", size(everything))
        .replace("{{README}}", rel(PACK / "README.md"))
        .replace("{{COUNT_MARK}}", str(counts["mark"]))
        .replace("{{COUNT_HORIZONTAL}}", str(counts["horizontal"]))
        .replace("{{COUNT_STACKED}}", str(counts["stacked"]))
        .replace("{{COUNT_ICONS}}", str(len(ICONS)))
        .replace("{{COUNT_PRINT}}", str(len(PRINT)))
        .replace("{{BUNDLES}}", bundle_links)
        .replace("{{LOGOS}}", "".join(logo_section(i + 1, *l) for i, l in enumerate(LOCKUPS)))
        .replace("{{ICONS}}", "".join(icon_card(*i) for i in ICONS))
        .replace("{{PRINT}}", "".join(print_card(*p) for p in PRINT))
        .replace("{{COLOURS}}", "".join(colour_card(*c) for c in COLOURS))
        .replace(
            "{{NOTES}}",
            "".join(
                f'<li class="note reveal"><span class="mono">{i + 1:02d}</span><div><h4>{t}</h4><p>{escape(d)}</p></div></li>'
                for i, (t, d) in enumerate(NOTES)
            ),
        )
    )
    (ROOT / "index.html").write_text(out)
    print("wrote index.html")


if __name__ == "__main__":
    main()
