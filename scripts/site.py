#!/usr/bin/env python3
"""Writes the club site (index, news, matches, squad, gallery, club, join).

Everything the site says lives in the data at the top of this file: games,
news, squad, links. Change it here, then run from the repo root:

    python3 scripts/site.py

The brand pack under brand/ has its own generator, scripts/build.py.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "media/manifest.json").read_text())

SITE = "https://minervafc.hyuwa.dev/"

LINKS = {
    "instagram": "https://www.instagram.com/_minervafc/",
    "telegram": "https://t.me/+DzLqBHH04WA5MmZk",
    "community": "https://community.minerva.edu/ventures/114045",
    "matchtokyo": "https://www.matchtokyo.com",
    "matchtokyo_ig": "https://www.instagram.com/match_tokyo/",
}

# where each photo set came from, and who took it
SETS = {
    "2026-11-23-cup": {
        "title": "MATCH Tokyo 5-a-side Cup",
        "date": "23 Nov 2026",
        "place": "LFC International Academy Japan",
        "credit": 'Photos: <a href="https://www.instagram.com/shiroishi_photo/" target="_blank" rel="noopener">@shiroishi_photo</a>',
        "credit_text": "Photo: @shiroishi_photo",
    },
    "2026-10-23-yoyogi": {
        "title": "Matchday at Yoyogi Park",
        "date": "23 Oct 2026",
        "place": "Yoyogi Park",
        "credit": 'Photos: Molly Shiroishi (<a href="https://www.instagram.com/mshiroishi/" target="_blank" rel="noopener">@mshiroishi</a>)',
        "credit_text": "Photo: Molly Shiroishi (@mshiroishi)",
    },
    "2026-10-09-tennozu": {
        "title": "Minerva FC v a Cameroonian XI",
        "date": "9 Oct 2026",
        "place": "Tennozu Park",
        "credit": "Photos: Minerva FC",
        "credit_text": "Photo: Minerva FC",
    },
    "2026-09-18-shinagawa": {
        "title": "Game one v Tokyo locals",
        "date": "18 Sep 2026",
        "place": "Shinagawa Minami Futo Park",
        "credit": "Photos: Minerva FC",
        "credit_text": "Photo: Minerva FC",
    },
}

# newest first
MATCHES = [
    {
        "date": ("23", "Nov", "Mon"),
        "month": "November 2026",
        "comp": "MATCH Tokyo 5-a-side Cup",
        "opp": "Temple University Japan",
        "opp_short": "TUJ",
        "venue": "LFC International Academy Japan, Tokyo",
        "result": ("W", "w", "Win"),
        "note": "Seven Minervans, 7+ teams from across Tokyo.",
        "report": "news/5-a-side-cup-win-over-tuj.html",
        "photos": "2026-11-23-cup",
    },
    {
        "date": ("13", "Nov", "Fri"),
        "month": "November 2026",
        "comp": "Friday game",
        "opp": "With MATCH Tokyo",
        "venue": "Called off: MATCH Tokyo had to travel",
        "result": ("OFF", "x", "Cancelled"),
        "off": True,
    },
    {
        "date": ("23", "Oct", "Fri"),
        "month": "October 2026",
        "comp": "Friendly",
        "opp": "Tokyo residents",
        "venue": "Yoyogi Park, Shibuya",
        "result": ("FT", "f", "Played"),
        "note": "About 8 Minervans. Free, thanks to MATCH Tokyo.",
        "report": "news/matchday-at-yoyogi-park.html",
        "photos": "2026-10-23-yoyogi",
    },
    {
        "date": ("09", "Oct", "Fri"),
        "month": "October 2026",
        "comp": "Friendly · 11-a-side",
        "opp": "Cameroonian XI & Tokyo residents",
        "venue": "Tennozu Park Soccer Field",
        "result": ("FT", "f", "Played"),
        "note": "About 10 Minervans, a full outfield team.",
        "report": "news/the-cameroon-game.html",
        "photos": "2026-10-09-tennozu",
    },
    {
        "date": ("18", "Sep", "Fri"),
        "month": "September 2026",
        "comp": "Friendly · Game one",
        "opp": "Tokyo locals",
        "venue": "Shinagawa Minami Futo Park",
        "result": ("FT", "f", "Played"),
        "note": "Eight Minervans. MATCH Tokyo covered the pitch.",
        "report": "news/game-one-v-tokyo-locals.html",
        "photos": "2026-09-18-shinagawa",
    },
]

# The squad stays off the site until SHOW_NAMES is True. Add "num", "pos" or
# "photo" (a path under media/) to a player as they come in.
SHOW_NAMES = False

SQUAD = [
    {"first": "Emmanuel", "last": "Angelo-Hyuwa", "role": "Founder & Lead"},
    {"first": "Cristian", "last": "Rosca", "tag": "M29"},
    {"first": "Chukwudaru", "last": "Vincent", "nick": "Praise", "tag": "M29"},
    {"first": "Xuen", "last": "Lin", "tag": "M29"},
    {"first": "Rafael", "last": "Sanchez"},
    {"first": "Andrzej", "last": "Firek"},
    {"first": "Asta", "last": "Gabriel"},
    {"first": "Sofiya", "last": "Fishman"},
    {"first": "Stephen", "last": "Kelly", "role": "Co-Lead"},
]

QUOTE = ("Let's get serious. By next semester, let's join a league.", "A Minerva FC player")


def photo(slug, name, base="", size="photos"):
    return f"{base}media/{size}/{slug}/{name}.jpg"


def dims(slug, name):
    for p in MANIFEST[slug]:
        if p["name"] == name:
            return p["w"], p["h"]
    raise KeyError(f"{slug}/{name} is not in media/manifest.json")


NEWS = [
    {
        "slug": "5-a-side-cup-win-over-tuj",
        "date": "23 Nov 2026",
        "tag": "Match report",
        "title": "Minerva FC beat Temple University Japan at the MATCH Tokyo Cup",
        "dek": "Seven Minervans, a holiday Monday, and a win over TUJ in a 5-a-side tournament with teams from across Tokyo.",
        "image": ("2026-11-23-cup", "minerva3"),
        "body": [
            "On Monday 23 November, a national holiday in Japan, Minerva FC entered MATCH Tokyo's 5-a-side tournament at the Liverpool FC International Academy Japan, one of more than seven teams from across the city.",
            "Numbers were always going to be tight. It was the Friendsgiving break, and an SLE had taken a lot of Minervans out of Tokyo on an excursion. Seven of us still made it, which in 5-a-side is a full team with subs.",
            "The highlight of the day was beating Temple University Japan. Everyone played with real passion, and it meant something to go up against another university in Tokyo and come out on top.",
            "<h2>Getting better as the day went on</h2>",
            "We didn't get the overall result we hoped for in the tournament. What stood out instead was how the team kept reworking the game plan between matches, moving people around to make the most of everyone's strengths, and getting better with every game.",
            "At one point we got into a huddle, hands in the middle, and did the chant. It's on the homepage with the sound on.",
            "Thank you to MATCH Tokyo for organising, and to everyone who played. Tokyo internationals, local teams and other universities all in one place is exactly what this club is for.",
        ],
        "gallery": "2026-11-23-cup",
    },
    {
        "slug": "matchday-at-yoyogi-park",
        "date": "23 Oct 2026",
        "tag": "Match report",
        "title": "Matchday at Yoyogi Park",
        "dek": "Game three took us to one of Tokyo's best-known parks, a short walk from Shibuya.",
        "image": ("2026-10-23-yoyogi", "dsc03214"),
        "body": [
            "For game three, MATCH Tokyo moved us from Tennozu to Yoyogi Park, a short walk from Shibuya. About eight Minervans came out on Friday 23 October to play among ourselves and with Tokyo residents.",
            "It was free to play, with MATCH Tokyo covering the cost again. Guys and girls, every level, and at least one strike taken in crocs.",
            "Some of us scored, and some of us ended up flat on the grass by the end.",
            "Minerva FC is bringing students together through football, wherever we are in the world. This semester, that's Tokyo, where we play with our partners at MATCH Tokyo.",
        ],
        "gallery": "2026-10-23-yoyogi",
    },
    {
        "slug": "the-cameroon-game",
        "date": "9 Oct 2026",
        "tag": "Match report",
        "title": "For 90 minutes, we were just a team",
        "dek": "Ten Minervans, an 11-a-side game against a team of Cameroonian players, and the moment the club clicked.",
        "image": ("2026-10-09-tennozu", "match-tokyo-2026-10-09-photo-1"),
        "body": [
            "On Friday 9 October we played 11-a-side at Tennozu Park against a team of Cameroonian players and Tokyo residents. Our founder on the game that showed where the club could go:",
            "“About 10 of us showed up, just enough for a full outfield team, and honestly I wasn't expecting much. We're not pros, and we'd barely played together.",
            "But a few minutes in, something clicked. It wasn't perfect football, but there was real teamwork, almost like a spark. It hit me that at Minerva we rarely get to work together as one unit like that. For 90 minutes we weren't classmates juggling assignments, we were just a team.",
            "After the game, one of our players sent a message to the group chat that stuck with me. It wasn't about the score, it was about what we could become if we kept showing up. That's when I could actually see the future of the club: not just Friday games, but Minervans working toward something together and making memories along the way.”",
            "QUOTE",
        ],
        "gallery": "2026-10-09-tennozu",
    },
    {
        "slug": "official-student-initiative",
        "date": "1 Oct 2026",
        "tag": "Club news",
        "title": "Minerva FC is now an official Student Initiative",
        "dek": "The club is live on the Minerva Community Portal, with a page anyone can follow.",
        "image": None,
        "body": [
            "Minerva FC is now an official Student Initiative at Minerva University, and our page is live on the Community Portal.",
            "The club started in Buenos Aires, where M27s and M29s played together, including competitive games against outside teams. Since arriving in Tokyo we've been bringing it back, with friendlies against local players through our partners at MATCH Tokyo.",
            "Being an SI means more people can find us, and it gives the club a structure that can keep going from city to city instead of starting from zero after every rotation.",
            f'Follow the club on the <a href="{LINKS["community"]}" target="_blank" rel="noopener">Community Portal</a>, and join the <a href="{LINKS["telegram"]}" target="_blank" rel="noopener">Telegram group</a> for game dates.',
            "A quick note: Minerva FC is a student club. It isn't Minerva University's official varsity team.",
        ],
        "gallery": None,
    },
    {
        "slug": "game-one-v-tokyo-locals",
        "date": "18 Sep 2026",
        "tag": "Match report",
        "title": "Game one: Minerva FC v Tokyo locals",
        "dek": "Eight Minervans, a pitch by the shipping containers, and the start of a partnership with MATCH Tokyo.",
        "image": ("2026-09-18-shinagawa", "2026-09-18_minervafc_vs_tokyo_locals"),
        "body": [
            "Minerva FC's first game in Tokyo was on Friday 18 September at Shinagawa Minami Futo Park, against local players.",
            "Eight Minervans came out, guys and girls. That's a small number on paper, but it was proof the idea worked: students from all over the world, playing against people who actually live in the city.",
            "It was also the start of our partnership with MATCH Tokyo, a football community that runs games and friendlies across the city. Its founder, Matthew Chadwell, liked the idea of Minerva so much that he covered the entire pitch cost so we could start on a good footing.",
            "One university, many cities, one club. This was the first game of the Tokyo chapter.",
        ],
        "gallery": "2026-09-18-shinagawa",
    },
]


# ---------------------------------------------------------------------------
# chrome
# ---------------------------------------------------------------------------
NAV = [
    ("news.html", "News"),
    ("matches.html", "Matches"),
    ("squad.html", "Squad"),
    ("gallery.html", "Gallery"),
    ("club.html", "Club"),
]


def head(title, desc, base, path, image):
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{escape(title)}</title>
    <meta name="description" content="{escape(desc)}" />
    <meta property="og:title" content="{escape(title)}" />
    <meta property="og:description" content="{escape(desc)}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{SITE}{path}" />
    <meta property="og:image" content="{SITE}{image}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="theme-color" content="#0a0a0a" />
    <link rel="canonical" href="{SITE}{path}" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="{base}css/site.css" />
    <link rel="icon" type="image/png" sizes="32x32" href="{base}pack/icons/favicon-32.png" />
    <link rel="icon" type="image/png" sizes="64x64" href="{base}pack/icons/favicon-64.png" />
    <link rel="apple-touch-icon" href="{base}pack/icons/apple-touch-icon-180.png" />
  </head>
  <body>"""


def header(base, current):
    nav = "".join(
        f'<a href="{base}{f}"{" aria-current=\"page\"" if f == current else ""}>{label}</a>' for f, label in NAV
    )
    drawer = "".join(
        f'<a class="drawer__big" href="{base}{f}"{" aria-current=\"page\"" if f == current else ""}>{label}</a>'
        for f, label in NAV + [("join.html", "Join")]
    )
    return f"""
    <div class="utility">
      <div class="wrap">
        <nav aria-label="Elsewhere">
          <a href="{base}index.html" aria-current="true">Club</a>
          <a href="{LINKS['instagram']}" target="_blank" rel="noopener">Instagram</a>
          <a href="{LINKS['telegram']}" target="_blank" rel="noopener">Telegram</a>
          <a href="{LINKS['community']}" target="_blank" rel="noopener">Community Portal</a>
          <a href="{base}brand/">Brand pack</a>
        </nav>
        <p class="utility__where">Now playing in <b>Tokyo</b></p>
      </div>
    </div>

    <header class="header">
      <div class="wrap">
        <a class="crest" href="{base}index.html" aria-label="Minerva FC home">
          <img src="{base}pack/logo/svg/mark/minerva-mark-white.svg" alt="" width="39" height="46" />
          <span class="wordmark">Minerva FC</span>
        </a>
        <nav class="mainnav" aria-label="Main">{nav}</nav>
        <a class="btn btn--gold btn--sm header__cta" href="{base}join.html">Join the squad</a>
        <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="drawer"><i></i><i></i><i></i></button>
      </div>
    </header>

    <nav class="drawer" id="drawer" aria-label="Menu">
      {drawer}
      <div class="drawer__links">
        <a href="{LINKS['instagram']}" target="_blank" rel="noopener">Instagram</a>
        <a href="{LINKS['telegram']}" target="_blank" rel="noopener">Telegram</a>
        <a href="{LINKS['community']}" target="_blank" rel="noopener">Community Portal</a>
        <a href="{base}brand/">Brand pack</a>
      </div>
    </nav>
"""


def footer(base):
    return f"""
    <footer class="footer">
      <div class="wrap footer__top">
        <div class="footer__brand">
          <img src="{base}pack/logo/svg/mark/minerva-mark-white.svg" alt="" width="54" height="64" />
          <span class="wordmark">Minerva FC</span>
          <p>Minerva University's football club. Every level, every city, against the locals wherever we land.</p>
        </div>
        <div>
          <h4 class="kicker">Club</h4>
          <ul>
            <li><a href="{base}news.html">News</a></li>
            <li><a href="{base}matches.html">Matches</a></li>
            <li><a href="{base}squad.html">Squad</a></li>
            <li><a href="{base}gallery.html">Gallery</a></li>
            <li><a href="{base}club.html">Our story</a></li>
          </ul>
        </div>
        <div>
          <h4 class="kicker">Connect</h4>
          <ul>
            <li><a href="{LINKS['telegram']}" target="_blank" rel="noopener">Telegram group</a></li>
            <li><a href="{LINKS['instagram']}" target="_blank" rel="noopener">Instagram</a></li>
            <li><a href="{LINKS['community']}" target="_blank" rel="noopener">Community Portal</a></li>
            <li><a href="{base}join.html">Join the squad</a></li>
          </ul>
        </div>
        <div>
          <h4 class="kicker">More</h4>
          <ul>
            <li><a href="{LINKS['matchtokyo']}" target="_blank" rel="noopener">MATCH Tokyo</a></li>
            <li><a href="{base}brand/">Brand pack</a></li>
          </ul>
        </div>
      </div>
      <div class="wrap footer__bottom">
        <p>© <span data-year>2026</span> Minerva FC. A Student Initiative at Minerva University, not the university's official team. Photos by Molly Shiroishi (@mshiroishi), @shiroishi_photo and club members.</p>
        <p><a href="https://www.hyuwa.dev/" target="_blank" rel="noopener">Site by hyuwa.dev</a></p>
      </div>
    </footer>"""


def lightbox():
    return """
    <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true">
      <div class="lightbox__bar">
        <p data-caption></p>
        <button class="lightbox__close" type="button" aria-label="Close">×</button>
      </div>
      <div class="lightbox__stage">
        <img alt="" />
        <button class="lightbox__nav lightbox__nav--prev" type="button" data-prev aria-label="Previous photo">←</button>
        <button class="lightbox__nav lightbox__nav--next" type="button" data-next aria-label="Next photo">→</button>
      </div>
      <p class="lightbox__count" data-count></p>
    </div>"""


def tail(base, extra=""):
    return f"""{extra}
    <script type="speculationrules">
      {{ "prerender": [{{ "where": {{ "selector_matches": ".mainnav a, .card, .crest" }}, "eagerness": "moderate" }}] }}
    </script>
    <script src="{base}js/site.js" defer></script>
  </body>
</html>
"""


def page(file, title, desc, current, body, base="", image="media/photos/2026-11-23-cup/minerva3.jpg", extra=""):
    path = "" if file == "index.html" else file
    html = head(title, desc, base, path, image) + header(base, current) + "\n    <main>" + body + "\n    </main>\n" + footer(base) + tail(base, extra)
    out = ROOT / file
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", file)


# ---------------------------------------------------------------------------
# pieces
# ---------------------------------------------------------------------------
def news_card(n, base="", big=False):
    if n["image"]:
        slug, name = n["image"]
        media = f'<img src="{photo(slug, name, base, "photos" if big else "thumbs")}" alt="" loading="lazy" decoding="async" />'
    else:
        media = f'<div class="card__art"><img src="{base}pack/logo/svg/mark/minerva-mark-gold.svg" alt="" /></div>'
    tag_cls = "card__tag" if n["tag"] == "Match report" else "card__tag card__tag--green"
    return f"""
          <a class="card reveal" href="{base}news/{n['slug']}.html">
            <div class="card__media">{media}<span class="{tag_cls}">{n['tag']}</span></div>
            <div class="card__body">
              <span class="card__date">{n['date']}</span>
              <h3>{n['title']}</h3>
              <p>{n['dek']}</p>
            </div>
          </a>"""


def match_row(m, base=""):
    day, mon, wd = m["date"]
    label, kind, word = m["result"]
    links = ""
    if m.get("report"):
        links += f'<a class="link-arrow" href="{base}{m["report"]}">Report <i>→</i></a>'
    if m.get("photos"):
        links += f'<a class="link-arrow" href="{base}gallery.html#{m["photos"]}">Photos <i>→</i></a>'
    note = f'<p class="match__venue">{m["note"]}</p>' if m.get("note") else ""
    return f"""
          <article class="match{' match--off' if m.get('off') else ''}">
            <div class="match__when"><b>{day} {mon}</b><span>{wd}</span></div>
            <div>
              <p class="kicker match__comp">{m['comp']}</p>
              <div class="match__teams"><span>Minerva FC</span><span class="v">v</span><span>{m['opp']}</span></div>
              <p class="match__venue">{m['venue']}</p>
              {note}
            </div>
            <div class="match__side">
              <span class="result result--{kind}" title="{word}">{label}</span>
              <div class="match__links">{links}</div>
            </div>
          </article>"""


def player_card(p, base=""):
    num = p.get("num")
    initials = (p["first"][0] + p["last"][0]).upper()
    top = f'<span class="player__num">{num}</span>' if num else f'<span class="player__num player__num--none">{initials}</span>'
    tag = f'<span class="player__tag">{p["tag"]}</span>' if p.get("tag") else ""
    first = p["first"] + (f' “{p["nick"]}”' if p.get("nick") else "")
    role = p.get("role") or p.get("pos") or ""
    role_html = f'<p class="kicker player__role">{role}</p>' if role else ""
    ph = f'<div class="player__photo"><img src="{base}{p["photo"]}" alt="" loading="lazy" /></div>' if p.get("photo") else ""
    cls = "player player--black" if p.get("role") else "player"
    return f"""
          <article class="{cls} reveal">
            <div class="player__top">{top}{tag}</div>{ph}
            <div class="player__name"><span>{escape(first)}</span><b>{escape(p['last'])}</b>{role_html}</div>
          </article>"""


def join_card(base=""):
    return f"""
          <a class="player player--join reveal" href="{base}join.html">
            <div class="player__top"><span class="player__num">+</span></div>
            <div class="player__name"><span>Your name here</span><b>Join the squad</b><p class="kicker player__role" style="color:inherit">Any level · Every Friday</p></div>
          </a>"""


def gallery_items(slug, base="", limit=None):
    meta = SETS[slug]
    out = []
    for p in MANIFEST[slug][:limit]:
        name = p["name"]
        cap = f"{meta['title']}, {meta['place']}, {meta['date']}. {meta['credit_text']}"
        out.append(
            f"""
            <figure>
              <button type="button" data-full="{photo(slug, name, base)}" data-caption="{escape(cap)}" data-alt="{escape(meta['title'])}" aria-label="Open photo">
                <img src="{photo(slug, name, base, 'thumbs')}" alt="{escape(meta['title'])}, {escape(meta['place'])}" width="{min(p['w'], 720)}" height="{round(min(p['w'], 720) * p['h'] / p['w'])}" loading="lazy" decoding="async" />
              </button>
            </figure>"""
        )
    return "".join(out)


def join_band(base=""):
    return f"""
      <section class="join">
        <div class="wrap">
          <p class="kicker" style="color:var(--gold)">Join Minerva FC</p>
          <h2 class="display">Come for the football.</h2>
          <p>Stay for the people. Friday games with Minervans and locals, any level, guys and girls. Never played before? Perfect.</p>
          <div class="join__btns">
            <a class="btn btn--gold" href="{LINKS['telegram']}" target="_blank" rel="noopener">Join the Telegram <i>→</i></a>
            <a class="btn btn--line" href="{LINKS['community']}" target="_blank" rel="noopener">Community Portal</a>
            <a class="btn btn--line" href="{LINKS['instagram']}" target="_blank" rel="noopener">Instagram</a>
          </div>
        </div>
      </section>"""


SOUND_ICON = """<svg class="off" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5Z"/><path d="m23 9-6 6M17 9l6 6"/></svg><svg class="on" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4V5Z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>"""


# ---------------------------------------------------------------------------
# pages
# ---------------------------------------------------------------------------
def home():
    last = MATCHES[0]
    mosaic = [("2026-11-23-cup", "minerva6"), ("2026-10-23-yoyogi", "dsc03175"), ("2026-11-23-cup", "minerva7"),
              ("2026-10-23-yoyogi", "dsc03169"), ("2026-10-23-yoyogi", "dsc03310")]
    mosaic_html = "".join(
        f'<a href="{photo(s, n)}" data-full="{photo(s, n)}" data-caption="{escape(SETS[s]["title"] + ", " + SETS[s]["date"] + ". " + SETS[s]["credit_text"])}"><img src="{photo(s, n, "", "thumbs")}" alt="{escape(SETS[s]["title"])}" loading="lazy" /></a>'
        for s, n in mosaic
    )
    body = f"""
      <section class="hero">
        <div class="hero__media">
          <video id="hero-video" autoplay muted loop playsinline preload="auto" poster="media/video/chant.jpg">
            <source src="media/video/chant.mp4" type="video/mp4" />
          </video>
        </div>
        <div class="wrap">
          <p class="kicker hero__kicker">Minerva University · Tokyo</p>
          <h1 class="display">One university. Many cities. One club.</h1>
          <p>Minerva FC is Minerva's football club. Every level, every Friday, against the locals wherever we land.</p>
          <div class="hero__cta">
            <a class="btn btn--gold" href="join.html">Join the squad <i>→</i></a>
            <a class="btn btn--line" href="{last['report']}">Latest: we beat TUJ</a>
          </div>
        </div>
        <button class="sound" id="sound" type="button" aria-pressed="false">{SOUND_ICON}<span class="label">Hear the huddle</span></button>
      </section>

      <section class="strip" aria-label="Matchday">
        <div class="wrap">
          <div class="strip__cell">
            <p class="kicker strip__label">Last result · {last['comp']}</p>
            <div class="fixture">
              <div class="fixture__team"><img src="pack/logo/svg/mark/minerva-mark-white.svg" alt="" />Minerva FC</div>
              <span class="result result--w">WIN</span>
              <div class="fixture__team">{last['opp']}<span class="badge-text">{last['opp_short']}</span></div>
            </div>
            <p class="strip__meta">{last['date'][2]} {last['date'][0]} {last['date'][1]} · {last['venue']}</p>
          </div>
          <div class="strip__cell">
            <p class="kicker strip__label">Next up</p>
            <p class="strip__next">Next game drops in the Telegram</p>
            <a class="link-arrow" href="{LINKS['telegram']}" target="_blank" rel="noopener" style="color:var(--gold)">Get the dates <i>→</i></a>
          </div>
          <div class="strip__cell">
            <p class="kicker strip__label">Tokyo 2026 so far</p>
            <div class="stats">
              <div class="stat"><b>4</b><span>Games<br />played</span></div>
              <div class="stat"><b>55+</b><span>Players across<br />our games</span></div>
              <div class="stat"><b>1</b><span>Partner,<br />MATCH Tokyo</span></div>
            </div>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section__head">
            <h2 class="display section__title">Latest <em>news</em></h2>
            <a class="link-arrow" href="news.html">All news <i>→</i></a>
          </div>
          <div class="news news--feature">{''.join(news_card(n, big=(i == 0)) for i, n in enumerate(NEWS[:5]))}
          </div>
        </div>
      </section>

      <section class="section section--black">
        <div class="wrap">
          <div class="section__head">
            <div>
              <h2 class="display section__title">Inside the <em>huddle</em></h2>
              <p class="section__sub">Matchday at the MATCH Tokyo Cup, 23 November. Turn the sound up for the chant.</p>
            </div>
            <a class="link-arrow" href="gallery.html#video">All video <i>→</i></a>
          </div>
          <div class="reel">
            <div class="clip"><video controls playsinline preload="none" poster="media/video/chant.jpg"><source src="media/video/chant.mp4" type="video/mp4" /></video><span class="kicker clip__label">The chant</span></div>
            <div class="reel__side">
              <div class="clip"><video controls playsinline preload="none" poster="media/video/warmup.jpg"><source src="media/video/warmup.mp4" type="video/mp4" /></video><span class="kicker clip__label">Before kick-off</span></div>
              <div class="clip"><video controls playsinline preload="none" poster="media/video/match.jpg"><source src="media/video/match.mp4" type="video/mp4" /></video><span class="kicker clip__label">In play</span></div>
            </div>
          </div>
        </div>
      </section>

{squad_home()}
      <section class="section section--green">
        <div class="wrap split">
          <div>
            <p class="kicker" style="color:var(--gold)">The club</p>
            <blockquote class="bigquote reveal">{QUOTE[0]}</blockquote>
            <cite class="kicker">{QUOTE[1]}</cite>
          </div>
          <div class="reveal">
            <p>Minerva FC started in Buenos Aires, where M27s and M29s played together. In Tokyo it became an official Student Initiative, and now plays every week against local players through our partners at MATCH Tokyo.</p>
            <p>It's open to every Minervan, whatever your level, and it goes wherever Minerva goes.</p>
            <a class="btn btn--white" href="club.html">Our story <i>→</i></a>
          </div>
        </div>
      </section>

      <section class="section section--black">
        <div class="wrap">
          <div class="section__head">
            <h2 class="display section__title">Gallery</h2>
            <a class="link-arrow" href="gallery.html">All photos <i>→</i></a>
          </div>
          <div class="mosaic">{mosaic_html}</div>
        </div>
      </section>

      <section class="section on-light">
        <div class="wrap">
          <div class="partner reveal">
            <div class="partner__logo">Match<br />Tokyo</div>
            <div>
              <p class="kicker">Club partner</p>
              <h3>MATCH Tokyo</h3>
              <p>A football community that runs games and friendlies across the city. Its founder, Matthew Chadwell, has backed Minerva FC since our first game, from pitch costs to finding us opponents.</p>
            </div>
            <a class="btn btn--black" href="{LINKS['matchtokyo']}" target="_blank" rel="noopener">Visit <i>→</i></a>
          </div>
        </div>
      </section>
{join_band()}"""
    page("index.html", "Minerva FC · One university. Many cities. One club.",
         "Minerva FC is Minerva University's football club. Every level, every Friday, against the locals wherever we land. Now playing in Tokyo.",
         "index.html", body, extra=lightbox())


def squad_home():
    if SHOW_NAMES:
        return f"""
      <section class="section section--paper">
        <div class="wrap">
          <div class="rail" data-rail>
            <div class="section__head">
              <div>
                <h2 class="display section__title">The <em>squad</em></h2>
                <p class="section__sub">Minervans from all over the world. Squad numbers arrive with our first kit.</p>
              </div>
              <div style="display:flex;gap:18px;align-items:center">
                <a class="link-arrow" href="squad.html">Full squad <i>→</i></a>
                <div class="rail__btns"><button type="button" data-prev aria-label="Scroll back">←</button><button type="button" data-next aria-label="Scroll on">→</button></div>
              </div>
            </div>
            <div class="rail__track">{''.join(player_card(p) for p in SQUAD)}{join_card()}
            </div>
          </div>
        </div>
      </section>
"""
    return f"""
      <section class="section section--paper">
        <div class="wrap split">
          <div class="split__media reveal"><img src="{photo('2026-11-23-cup', 'minerva3')}" alt="Minerva FC in yellow bibs at the MATCH Tokyo Cup" /></div>
          <div class="reveal">
            <p class="kicker" style="color:var(--green)">The squad</p>
            <h2 class="display section__title" style="margin:12px 0 18px">Minervans from <em>everywhere</em></h2>
            <p>Every class, every level, guys and girls, from all over the world. The full squad, with numbers and positions, arrives with our first kit.</p>
            <a class="btn btn--black" href="squad.html">Meet the squad <i>→</i></a>
          </div>
        </div>
      </section>
"""


def pagehead(kicker, title, sub, img=None, base="", cls=""):
    bg = f'<div class="pagehead__bg"><img src="{photo(*img, base)}" alt="" /></div>' if img else ""
    return f"""
      <section class="pagehead {cls}">{bg}
        <div class="wrap">
          <span class="kicker">{kicker}</span>
          <h1 class="display">{title}</h1>
          {f'<p>{sub}</p>' if sub else ''}
        </div>
      </section>"""


def news_page():
    body = pagehead("Minerva FC", "News", "Match reports and club news from Tokyo.", ("2026-11-23-cup", "minerva6")) + f"""
      <section class="section section--paper">
        <div class="wrap">
          <div class="news">{''.join(news_card(n) for n in NEWS)}
          </div>
        </div>
      </section>
{join_band()}"""
    page("news.html", "News · Minerva FC", "Match reports and club news from Minerva FC in Tokyo.", "news.html", body)


def article_pages():
    for i, n in enumerate(NEWS):
        base = "../"
        paras = []
        for b in n["body"]:
            if b == "QUOTE":
                paras.append(f'<blockquote class="quote"><p>“{QUOTE[0]}”</p><cite>{QUOTE[1]}, in the group chat after the game</cite></blockquote>')
            elif b.startswith("<h2>"):
                paras.append(b)
            else:
                paras.append(f"<p>{b}</p>")
        gallery = ""
        credit = ""
        if n["gallery"]:
            credit = f'<p class="article__credit">{SETS[n["gallery"]]["credit"]}</p>'
            gallery = f"""
      <section class="section section--black">
        <div class="wrap">
          <div class="section__head">
            <h2 class="display section__title">Photos</h2>
            <a class="link-arrow" href="{base}gallery.html#{n['gallery']}">Open in gallery <i>→</i></a>
          </div>
          <div class="masonry{' masonry--few' if len(MANIFEST[n['gallery']]) < 4 else ''}">{gallery_items(n['gallery'], base, 12)}
          </div>
        </div>
      </section>"""
        more = [m for m in NEWS if m is not n][:3]
        img = n["image"]
        body = pagehead(f"{n['tag']} · {n['date']}", n["title"], n["dek"], img, base, "pagehead--article") + f"""
      <section class="section">
        <div class="wrap">
          <article class="article">
            <div class="article__body">{''.join(paras)}</div>
            {credit}
          </article>
        </div>
      </section>{gallery}
      <section class="section section--paper">
        <div class="wrap">
          <div class="section__head"><h2 class="display section__title">More <em>news</em></h2><a class="link-arrow" href="{base}news.html">All news <i>→</i></a></div>
          <div class="news" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">{''.join(news_card(m, base) for m in more)}
          </div>
        </div>
      </section>
{join_band(base)}"""
        image = photo(*img) if img else "pack/icons/social-avatar-green-1080.png"
        page(f"news/{n['slug']}.html", f"{n['title']} · Minerva FC", n["dek"], "news.html", body, base=base, image=image, extra=lightbox())


def matches_page():
    months = []
    for m in MATCHES:
        if not months or months[-1][0] != m["month"]:
            months.append((m["month"], []))
        months[-1][1].append(m)
    rows = "".join(
        f'<div class="results__month"><h3>{mon}</h3></div>' + "".join(match_row(m) for m in ms) for mon, ms in months
    )
    body = pagehead("Tokyo 2026", "Matches", "Every game we've played in Tokyo, newest first.", ("2026-11-23-cup", "minerva8")) + f"""
      <section class="section section--paper">
        <div class="wrap">
          <div class="next">
            <div class="next__copy">
              <p class="kicker">Next fixture</p>
              <h2 class="display">To be announced</h2>
              <p>Games are usually on Fridays, 1 to 3pm, through MATCH Tokyo. Dates, pitches and polls go up in the Telegram group first.</p>
              <div class="hero__cta">
                <a class="btn btn--gold" href="{LINKS['telegram']}" target="_blank" rel="noopener">Get the dates <i>→</i></a>
                <a class="btn btn--line" href="join.html">How it works</a>
              </div>
            </div>
            <div class="next__media"><img src="{photo('2026-11-23-cup', 'minerva4')}" alt="Minerva FC in yellow bibs before the MATCH Tokyo Cup" /></div>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section__head"><h2 class="display section__title">Results</h2></div>
          <div class="results">{rows}
          </div>
        </div>
      </section>
{join_band()}"""
    page("matches.html", "Matches · Minerva FC", "Minerva FC fixtures and results in Tokyo.", "matches.html", body)


def squad_grid():
    if SHOW_NAMES:
        return f'<div class="squad">{"".join(player_card(p) for p in SQUAD)}{join_card()}\n          </div>'
    teams = [("2026-11-23-cup", "minerva3"), ("2026-10-09-tennozu", "match-tokyo-2026-10-09-photo-1"), ("2026-09-18-shinagawa", "2026-09-18_minervafc_vs_tokyo_locals")]
    cards = "".join(
        f"""
          <figure class="teamshot reveal">
            <button type="button" data-full="{photo(s, n)}" data-caption="{escape(SETS[s]['title'] + ', ' + SETS[s]['place'] + ', ' + SETS[s]['date'] + '. ' + SETS[s]['credit_text'])}" aria-label="Open photo">
              <img src="{photo(s, n, '', 'thumbs')}" alt="{escape(SETS[s]['title'])}" loading="lazy" />
            </button>
            <figcaption><span class="kicker">{SETS[s]['date']}</span>{SETS[s]['title']}</figcaption>
          </figure>"""
        for s, n in teams
    )
    return f'<div class="teams">{cards}{join_card()}\n          </div>'


def leads():
    if not SHOW_NAMES:
        return ""
    return "".join(
        f'<article class="staff__card reveal"><p class="kicker">{p["role"]}</p><h3>{escape(p["first"] + " " + p["last"])}</h3></article>'
        for p in SQUAD if p.get("role")
    )


def squad_page():
    body = pagehead("Tokyo 2026", "Squad", "The Minervans who've played for the club in Tokyo. Squad numbers arrive with our first kit.", ("2026-11-23-cup", "minerva3")) + f"""
      <section class="section section--paper">
        <div class="wrap">
          <div class="section__head">
            <div>
              <h2 class="display section__title">First <em>team</em></h2>
              {'' if SHOW_NAMES else '<p class="section__sub">Player profiles, numbers and positions are on the way with our first kit. Until then, here are the teams so far.</p>'}
            </div>
          </div>
          {squad_grid()}
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section__head"><h2 class="display section__title">Club &amp; <em>partners</em></h2></div>
          <div class="staff">
{leads()}            <article class="staff__card reveal"><p class="kicker">Club partner</p><h3>Matthew Chadwell</h3><p>Founder of <a href="{LINKS['matchtokyo']}" target="_blank" rel="noopener">MATCH Tokyo</a>. Finds us pitches and opponents across the city.</p></article>
            <article class="staff__card reveal"><p class="kicker">Photography</p><h3>Molly Shiroishi</h3><p>Shot our Yoyogi Park matchday. <a href="https://www.instagram.com/mshiroishi/" target="_blank" rel="noopener">@mshiroishi</a></p></article>
          </div>
        </div>
      </section>
{join_band()}"""
    page("squad.html", "Squad · Minerva FC", "The Minerva FC squad in Tokyo.", "squad.html", body, extra=lightbox())


def gallery_page():
    order = ["2026-11-23-cup", "2026-10-23-yoyogi", "2026-10-09-tennozu", "2026-09-18-shinagawa"]
    tabs = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-filter="{s}" aria-pressed="false">{SETS[s]["date"]} · {SETS[s]["place"].split(",")[0]}</button>'
        for s in order
    ) + '<button type="button" data-filter="video" aria-pressed="false">Video</button>'
    groups = "".join(
        f"""
          <section class="gallery-group" data-group="{s}" id="{s}">
            <div class="gallery-group__head">
              <h2 class="display">{SETS[s]['title']}</h2>
              <p>{SETS[s]['place']} · {SETS[s]['date']} · {SETS[s]['credit']}</p>
            </div>
            <div class="masonry{' masonry--few' if len(MANIFEST[s]) < 4 else ''}">{gallery_items(s)}
            </div>
          </section>"""
        for s in order
    )
    clips = [("chant", "The chant"), ("warmup", "Before kick-off"), ("match", "In play"), ("bench", "On the bench")]
    video = f"""
          <section class="gallery-group" data-group="video" id="video">
            <div class="gallery-group__head">
              <h2 class="display">Video</h2>
              <p>MATCH Tokyo 5-a-side Cup · 23 Nov 2026 · Filmed by the squad</p>
            </div>
            <div class="reel" style="grid-template-columns:1fr 1fr">{''.join(f'<div class="clip"><video controls playsinline preload="none" poster="media/video/{v}.jpg"><source src="media/video/{v}.mp4" type="video/mp4" /></video><span class="kicker clip__label">{label}</span></div>' for v, label in clips)}</div>
          </section>"""
    body = pagehead("Tokyo 2026", "Gallery", "Every matchday so far, in photos and video.", ("2026-10-23-yoyogi", "dsc03310")) + f"""
      <nav class="tabs" aria-label="Filter by game"><div class="wrap">{tabs}</div></nav>
      <section class="section section--black">
        <div class="wrap">{video}{groups}
        </div>
      </section>
{join_band()}"""
    page("gallery.html", "Gallery · Minerva FC", "Photos and video from every Minerva FC matchday in Tokyo.", "gallery.html", body, extra=lightbox())


def club_page():
    body = pagehead("Our story", "One club. Many cities.", "Minerva students live in a new city every semester. Minerva FC is how we meet each one, through football.", ("2026-10-09-tennozu", "match-tokyo-2026-10-09-photo-1")) + f"""
      <section class="section">
        <div class="wrap split">
          <div class="reveal">
            <p class="kicker" style="color:var(--green)">Who we are</p>
            <h2 class="display section__title" style="margin:12px 0 20px">For every <em>Minervan</em></h2>
            <p>Minerva FC is Minerva University's football club, and it's open to every Minervan who wants to play, whatever their level. Teams are mixed, guys and girls, and our players range from properly competitive to people who just want to have fun.</p>
            <p>Every game is a chance to meet the city. In Tokyo we play against local residents, international teams and other universities, set up through our partners at MATCH Tokyo.</p>
          </div>
          <div class="split__media reveal"><img src="{photo('2026-10-23-yoyogi', 'dsc03214')}" alt="Three Minerva FC players chase the ball at Yoyogi Park" /></div>
        </div>
      </section>

      <section class="section section--paper">
        <div class="wrap">
          <div class="values on-light">
            <div><b>Every level</b><span>Never played? Perfect. Competitive? Also perfect.</span></div>
            <div><b>Everyone</b><span>Mixed teams. Guys and girls, every class, every country.</span></div>
            <div><b>Every city</b><span>Wherever Minerva goes, the club goes too.</span></div>
            <div><b>Meet the city</b><span>We play the locals. That's the whole point.</span></div>
          </div>
        </div>
      </section>

      <section class="section section--black">
        <div class="wrap">
          <div class="section__head"><h2 class="display section__title">Tokyo, <em>by the numbers</em></h2></div>
          <div class="numbers">
            <div><b>4</b><span>Games played since September</span></div>
            <div><b>55+</b><span>Players across our games, Minervans and locals</span></div>
            <div><b>7+</b><span>Teams at the MATCH Tokyo Cup</span></div>
            <div><b>1</b><span>Win over Temple University Japan</span></div>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="wrap split" style="align-items:start">
          <div>
            <p class="kicker" style="color:var(--green)">The story so far</p>
            <h2 class="display section__title" style="margin:12px 0 0">From Buenos Aires <em>to Tokyo</em></h2>
          </div>
          <ol class="timeline">
            <li class="reveal"><p class="kicker">Buenos Aires</p><h3>Where it started</h3><p>M27s and M29s played together, including competitive games against outside teams.</p></li>
            <li class="reveal"><p class="kicker">18 Sep 2026</p><h3>Game one in Tokyo</h3><p>Eight Minervans against local players at Shinagawa. MATCH Tokyo covered the pitch.</p></li>
            <li class="reveal"><p class="kicker">1 Oct 2026</p><h3>Official Student Initiative</h3><p>Minerva FC goes live on the <a href="{LINKS['community']}" target="_blank" rel="noopener">Community Portal</a>.</p></li>
            <li class="reveal"><p class="kicker">9 Oct 2026</p><h3>The Cameroon game</h3><p>A full outfield team, 11-a-side at Tennozu Park. The day the team clicked.</p></li>
            <li class="reveal"><p class="kicker">23 Oct 2026</p><h3>Yoyogi Park</h3><p>Matchday a short walk from Shibuya.</p></li>
            <li class="reveal"><p class="kicker">23 Nov 2026</p><h3>The MATCH Tokyo Cup</h3><p>5-a-side against 7+ teams. We beat Temple University Japan.</p></li>
            <li class="reveal is-next"><p class="kicker">Next</p><h3>A league, a kit, the next city</h3><p>Proper training, our first kit, more university friendlies, and taking the club to the next city on the rotation.</p></li>
          </ol>
        </div>
      </section>

      <section class="section section--green">
        <div class="wrap">
          <blockquote class="bigquote reveal">{QUOTE[0]}</blockquote>
          <cite class="kicker">{QUOTE[1]}</cite>
        </div>
      </section>

      <section class="section on-light">
        <div class="wrap">
          <div class="partner reveal">
            <div class="partner__logo">Match<br />Tokyo</div>
            <div>
              <p class="kicker">Club partner</p>
              <h3>MATCH Tokyo</h3>
              <p>MATCH Tokyo runs games and friendlies between teams across the city. Its founder, Matthew Chadwell, loved the idea of Minerva so much that he covered our first pitch, and he has helped with costs, pitches and opponents ever since.</p>
            </div>
            <a class="btn btn--black" href="{LINKS['matchtokyo_ig']}" target="_blank" rel="noopener">@match_tokyo <i>→</i></a>
          </div>
          <p class="section__sub" style="margin-top:40px">Minerva FC is a Student Initiative at Minerva University, not the university's official team. Crest, colours and logo files are in the <a href="brand/" style="color:var(--green)">brand pack</a>.</p>
        </div>
      </section>
{join_band()}"""
    page("club.html", "Our story · Minerva FC", "How Minerva FC went from Buenos Aires to Tokyo, and where it goes next.", "club.html", body)


def join_page():
    body = pagehead("Join Minerva FC", "Come and play", "Every Minervan is welcome, whatever your level. Here's how it works.", ("2026-11-23-cup", "minerva")) + f"""
      <section class="section">
        <div class="wrap">
          <div class="facts">
            <div><p class="kicker">When</p><h3>Fridays, 1 to 3pm</h3><p>Most weeks, with the odd weekend or holiday tournament. Dates go up in the Telegram group.</p></div>
            <div><p class="kicker">Where</p><h3>Around Tokyo</h3><p>Usually Tennozu Park, walkable from res. We've also played Yoyogi Park, Shinagawa and the LFC International Academy.</p></div>
            <div><p class="kicker">Who</p><h3>Everyone</h3><p>Every level, guys and girls, any class. You can also just come and watch.</p></div>
            <div><p class="kicker">Cost</p><h3>Around ¥1,000</h3><p>MATCH Tokyo subsidises our games, and some have been free. Check each game's post.</p></div>
            <div><p class="kicker">Bring</p><h3>Boots or trainers</h3><p>Turf shoes or boots are best, but trainers work. Bring water and a towel if there are showers.</p></div>
            <div><p class="kicker">Sign up</p><h3>React to the poll</h3><p>Each game gets a poll in the Telegram. React so we know numbers, and tell us early if you can't make it.</p></div>
          </div>
          <div class="hero__cta on-light" style="margin-top:36px">
            <a class="btn btn--black" href="{LINKS['telegram']}" target="_blank" rel="noopener">Join the Telegram group <i>→</i></a>
            <a class="btn btn--line" href="{LINKS['community']}" target="_blank" rel="noopener">Follow on the Community Portal</a>
            <a class="btn btn--line" href="{LINKS['instagram']}" target="_blank" rel="noopener">Instagram</a>
          </div>
        </div>
      </section>

      <section class="section section--paper">
        <div class="wrap">
          <div class="section__head"><h2 class="display section__title">Questions</h2></div>
          <div class="faq">
            <details><summary>Do I need to be good?</summary><p>No. Some of us are competitive and some of us are just there to have fun, and the mix is the point. If you roughly know how football works, you're more than welcome.</p></details>
            <details><summary>Who do we play against?</summary><p>Local and international players in Tokyo, set up through MATCH Tokyo. So far that's included Tokyo residents, a team of Cameroonian players and Temple University Japan.</p></details>
            <details><summary>I'm not a Minervan. Can I play?</summary><p>Minerva FC is a club for Minerva students, but MATCH Tokyo opens our games up to other players to make up full teams. Ask in the <a href="{LINKS['telegram']}" target="_blank" rel="noopener">Telegram group</a>.</p></details>
            <details><summary>What if I can't make it after saying yes?</summary><p>Tell us in the group as early as you can. Pitches are booked for a set number of players, and late drop-outs can mean cancellation fees.</p></details>
            <details><summary>Do you take photos?</summary><p>Yes, we take photos at games for Instagram and for Minerva. If you'd rather not be in them, just tell us and we'll keep you out.</p></details>
          </div>
        </div>
      </section>
{join_band()}"""
    page("join.html", "Join · Minerva FC", "How to play for Minerva FC in Tokyo: when, where, cost and how to sign up.", "join.html", body)


if __name__ == "__main__":
    home()
    news_page()
    article_pages()
    matches_page()
    squad_page()
    gallery_page()
    club_page()
    join_page()
