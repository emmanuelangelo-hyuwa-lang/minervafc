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
from itertools import groupby

from layout import LINKS, NAV, footer, header

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "media/manifest.json").read_text())

SITE = "https://minervafc.hyuwa.dev/"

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
            'At one point we got into a huddle, hands in the middle, and did the chant. You can hear it in <a href="../gallery.html#video">the matchday films</a>.',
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
CUP = "2026-11-23-cup"
YOYOGI = "2026-10-23-yoyogi"
ALBUM_COVERS = {CUP: "minerva6", YOYOGI: "dsc03243"}
FILMS = [("chant", "The huddle"), ("warmup", "Before kick-off"), ("match", "In play"), ("bench", "On the bench")]


def shot(album, name, alt="", base="", priority=False, sizes="(max-width: 700px) 100vw, 55vw"):
    width, height = dims(album, name)
    src = photo(album, name, base)
    thumb = photo(album, name, base, "thumbs")
    hint = 'fetchpriority="high"' if priority else 'loading="lazy"'
    return f'<img src="{src}" srcset="{thumb} {min(720, width)}w, {src} {width}w" sizes="{sizes}" width="{width}" height="{height}" alt="{escape(alt)}" {hint} decoding="async">'


def album_cover(album):
    return ALBUM_COVERS.get(album, MANIFEST[album][0]["name"])


def button(label, url, kind="solid"):
    return f'<a class="action {kind}" href="{escape(url)}">{label}<i aria-hidden="true">↗</i></a>'


def section_head(title, link="", label=""):
    more = button(label, link, "text-link") if link else ""
    return f'<div class="section-head"><h2>{title}</h2>{more}</div>'


def intro(label, title, sub=""):
    return f'<header class="section-intro frame"><p class="micro flag">{label}</p><h1>{title}</h1><p class="intro-sub">{sub}</p></header>'


def photo_viewer():
    return """<dialog class="viewer-photo" id="photo-panel" aria-label="Matchday photo">
      <div class="panel-head"><span class="micro" data-count></span><button type="button" data-close aria-label="Close photo">×</button></div>
      <div class="photo-stage"><button type="button" data-step="-1" aria-label="Previous photo">←</button>
      <img alt=""><button type="button" data-step="1" aria-label="Next photo">→</button></div>
      <p class="photo-caption" data-caption></p></dialog>"""


def page(file, title, desc, body, current=None, viewer=False, image=None):
    base = "../" if "/" in file else ""
    current = current or file
    image = image or photo(CUP, "minerva6")
    markup = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Minerva FC</title><meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#121a16"><meta property="og:title" content="{escape(title)} · Minerva FC">
<meta property="og:description" content="{escape(desc)}"><meta property="og:type" content="{'article' if base else 'website'}">
<meta property="og:image" content="{SITE}{image}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{'' if file == 'index.html' else file}"><meta property="og:url" content="{SITE}{'' if file == 'index.html' else file}">
<link rel="icon" href="{base}pack/icons/favicon-32.png"><link rel="apple-touch-icon" href="{base}pack/icons/apple-touch-icon-180.png">
<link rel="preload" href="{base}fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}css/site.css"><script defer src="{base}js/site.js"></script>
</head><body>{header(base, current)}
<main id="top">{body}</main>{footer(base)}{photo_viewer() if viewer else ""}
</body></html>"""
    (ROOT / file).write_text(markup + "\n")


def story_card(story, base="", feature=False, priority=False):
    media = shot(*story["image"], base=base, priority=priority) if story["image"] else f'<img class="insignia" src="{base}pack/logo/svg/mark/minerva-mark-black.svg" alt="">'
    return f"""<a class="dispatch{' dispatch-lead' if feature else ''}" data-category="{story['tag']}" href="{base}news/{story['slug']}.html">
      <div class="dispatch-picture">{media}<span class="round-arrow" aria-hidden="true">↗</span></div>
      <div class="dispatch-copy"><p class="micro">{story['tag']} <i>/</i> {story['date']}</p>
      <h3>{story['title']}</h3>{f"<p>{story['dek']}</p>" if feature else ""}</div></a>"""


def album_card(album):
    meta = SETS[album]
    return f"""<a class="album-card" href="gallery.html#{album}">{shot(album, album_cover(album))}
      <div><p class="micro">{meta['date']} · {len(MANIFEST[album])} photos</p><h3>{meta['title']} <i>↗</i></h3></div></a>"""


def film_room():
    queue = "".join(f'<a class="film-choice" href="media/video/{key}.mp4" data-film="{key}" aria-current="{str(i == 0).lower()}"><img loading="lazy" src="media/video/{key}.jpg" alt=""><span>{label}</span><i aria-hidden="true">▶</i></a>' for i, (key, label) in enumerate(FILMS))
    return f"""<div class="film-grid"><div><video data-player controls playsinline preload="none" aria-label="The huddle" poster="media/video/chant.jpg" src="media/video/chant.mp4"></video>
      <p class="film-caption"><b data-film-label>The huddle</b><span>Filmed by the squad · Tokyo Cup</span></p></div>
      <div class="film-list" aria-label="Choose a matchday film">{queue}</div></div>"""


def latest_result():
    game = next(g for g in MATCHES if not g.get("off"))
    return f"""<section class="result-wire" aria-label="Latest result"><div class="frame">
      <div class="wire-label"><span class="micro signal">Latest result</span><strong>{game['comp']}</strong></div>
      <div class="wire-teams"><img src="pack/logo/svg/mark/minerva-mark-white.svg" alt=""><b>Minerva FC</b><span>{game['result'][2]}</span><b>{game.get('opp_short',game['opp'])}</b></div>
      <a href="{game.get('report','matches.html')}">Match report ↗</a></div></section>"""


def home():
    actor = shot(YOYOGI, "dsc03310", priority=True, sizes="(max-width: 700px) 115vw, 80vw")
    poster = f"""<section class="programme"><div class="poster-lines" aria-hidden="true"></div>
      <div class="poster-disc" aria-hidden="true"><span lang="ja">東京</span></div>
      <div class="player-art" aria-hidden="true"><div class="runner">{actor}</div><div class="ball">{actor}</div></div>
      <div class="frame programme-inner"><div class="poster-copy">
        <p class="micro flag">Minerva University Football Club</p>
        <h1>Many cities.<br><em>One club.</em></h1>
        <p class="poster-dek">Born in Buenos Aires. Playing in Tokyo.<br>Football wherever Minerva lands.</p>
        <div class="actions">{button("Explore the club","club.html")}<a class="watch" href="#films"><span>▶</span> Watch the huddle</a></div>
      </div></div>
      <div class="poster-foot frame"><span>Yoyogi Park <i>/</i> Tokyo, JP</span><span>Photography · Molly Shiroishi</span></div>
      </section>"""
    stories = "".join(story_card(n, feature=(i == 0)) for i, n in enumerate(NEWS[:3]))
    body = poster + latest_result() + f"""
      <section class="frame block">{section_head('The newsroom','news.html','All stories')}<div class="edition">{stories}</div></section>
      <section class="cinema block" id="films"><div class="frame">{section_head('Film room','gallery.html#video','Video archive')}{film_room()}</div></section>
      <section class="frame block">{section_head('On the touchline','gallery.html','All albums')}<div class="albums">{''.join(album_card(s) for s in list(SETS)[:2])}</div></section>
      <section class="recruit"><div class="frame"><div><p class="micro flag">Open to every Minervan</p><h2>Play on Friday.</h2></div>{button('Join the squad','join.html')}</div></section>"""
    page("index.html", "Many cities. One club.", "Minerva University's football club. Explore Tokyo matchdays, results, films and Friday games.", body, image=photo(YOYOGI,"dsc03310"))


def news_page():
    filters = "".join(f'<button type="button" data-news-filter="{label}" aria-pressed="{str(i==0).lower()}">{label}</button>' for i,label in enumerate(["All stories", "Match report", "Club news"]))
    body = intro("Club desk", "The newsroom", "Reports from the pitch and news from around the club.")
    body += f'<section class="frame block compact"><div class="filters" aria-label="Story categories">{filters}</div><div class="news-grid">{"".join(story_card(n, priority=i < 3) for i,n in enumerate(NEWS))}</div></section>'
    page("news.html", "Newsroom", "Reports from the pitch and news from Minerva FC.", body)


def photo_grid(album, base="", limit=None):
    items = []
    meta = SETS[album]
    for i, item in enumerate(MANIFEST[album][:limit], 1):
        name = item["name"]
        alt = f"{meta['title']}, photo {i}"
        items.append(f'<a class="photo-tile" data-photo href="{photo(album,name,base)}" data-caption="{escape(meta["title"]+" · "+meta["credit_text"])}">{shot(album,name,alt,base,sizes="(max-width: 700px) 50vw, 28vw")}<span aria-hidden="true">⤢</span></a>')
    return '<div class="contact-sheet">' + "".join(items) + '</div>'


def article_pages():
    for n in NEWS:
        paragraphs = []
        for para in n["body"]:
            if para == "QUOTE":
                paragraphs.append(f'<blockquote>“{QUOTE[0]}”<cite>{QUOTE[1]}</cite></blockquote>')
            else:
                paragraphs.append(para if para.startswith("<h2>") else f"<p>{para}</p>")
        album = n["gallery"]
        image = shot(*n["image"],base="../",priority=True,sizes="100vw") if n["image"] else ""
        meta = SETS.get(album,{})
        body = f"""<header class="frame report-title"><a class="micro" href="../news.html">← Newsroom</a>
          <p class="micro flag">{n['tag']} / {n['date']}</p><h1>{n['title']}</h1><p>{n['dek']}</p></header>"""
        if image:
            body += f'<figure class="report-image frame">{image}<figcaption>{meta["credit"]} · {meta["place"]}</figcaption></figure>'
        sidebar = f'<div class="report-note"><p class="micro">Filed from</p><b>{meta["place"]}</b>{button("Match album","../gallery.html#"+album,"text-link")}</div>' if album else ""
        body += f'<section class="frame article-layout">{sidebar}<article class="prose">{"".join(paragraphs)}</article></section>'
        if album:
            body += f'<section class="gallery-band block"><div class="frame">{section_head("Matchday photos","../gallery.html#"+album,"Full album")}{photo_grid(album,"../",6)}</div></section>'
        body += f'<section class="frame block">{section_head("More from the club","../news.html","All stories")}<div class="news-grid">{"".join(story_card(m,"../") for m in [m for m in NEWS if m != n][:3])}</div></section>'
        page(f"news/{n['slug']}.html", n["title"], n["dek"], body, current="news.html", viewer=bool(album), image=photo(*n["image"]) if n["image"] else None)


def match_row(game):
    day, month, weekday = game["date"]
    links = []
    if game.get("report"):
        links.append(button("Report", game["report"], "text-link"))
    if game.get("photos"):
        links.append(button("Photos", "gallery.html#"+game["photos"], "text-link"))
    opponent = game["opp"]
    return f"""<article class="game-row">
      <p class="date-stub"><strong>{day}</strong><span>{weekday} / {month}</span></p>
      <div class="game-body"><p class="micro">{game['comp']}</p><h3>{'Minerva FC <i>v</i> ' if not game.get('off') else ''}{opponent}</h3>
      <p>{game['venue']}</p>{f"<p>{game['note']}</p>" if game.get("note") else ""}</div>
      <div class="game-end"><span class="outcome {game['result'][1]}">{game['result'][2]}</span><div>{''.join(links)}</div></div></article>"""


def matches_page():
    blocks = []
    for month, games in groupby(MATCHES, key=lambda m:m["month"]):
        blocks.append(f'<section class="month"><h2>{month}</h2>{"".join(match_row(m) for m in games)}</section>')
    body = intro("Tokyo season / 2026", "Match centre", "Fixtures, results and reports from the city.")
    body += f"""<div class="frame schedule">
      <div><nav class="jump"><a href="#results">Results ↓</a><a href="#next-fixture">Next fixture ↓</a></nav>
      <div id="results">{''.join(blocks)}</div></div>
      <aside class="fixture-pass" id="next-fixture"><div class="pass-photo">{shot(CUP,"minerva4","The team at the Tokyo Cup")}</div>
      <div class="pass-copy"><p class="micro flag">Next fixture</p><h2>Next kick-off</h2><p>The next date is still to be announced. Friday games usually run from 1 to 3pm. The squad posts the pitch and sign-up poll on Telegram.</p>
      {button("Get fixture updates",LINKS["telegram"])}</div></aside></div>"""
    page("matches.html","Match centre","Minerva FC fixtures and results in Tokyo.",body)


def gallery_page():
    links = '<a href="gallery.html" data-album="all" aria-current="true">All media</a>'
    groups = []
    for album, meta in SETS.items():
        links += f'<a href="#{album}" data-album="{album}">{meta["date"].split(" 2026")[0]}</a>'
        groups.append(f"""<section class="album-group" id="{album}" data-group="{album}">
          <div class="album-heading"><div><p class="micro">{meta['date']} · {len(MANIFEST[album])} photos</p><h2>{meta['title']}</h2></div>
          <p>{meta['place']}<br>{meta['credit']}</p></div>{photo_grid(album)}</section>""")
    links += '<a href="#video" data-album="video">Films</a>'
    body = intro("Matchday archive", "Gallery", "The season in photographs and film, from Shinagawa to the Tokyo Cup.")
    body += f"""<div class="frame block compact"><nav class="filters" aria-label="Choose a matchday">{links}</nav>
      {''.join(groups)}<section class="album-group" id="video" data-group="video">{section_head('Film room')}{film_room()}</section></div>"""
    page("gallery.html","Gallery","Every Tokyo matchday in photos and video.",body,viewer=True)


def squad_page():
    albums = [CUP, "2026-10-09-tennozu", "2026-09-18-shinagawa"]
    portraits = []
    for album in albums:
        meta = SETS[album]
        name = "minerva3" if album == CUP else album_cover(album)
        portraits.append(f"""<figure class="team-frame"><a href="{photo(album,name)}" data-photo data-caption="{escape(meta['title']+' · '+meta['credit_text'])}">{shot(album,name,meta['title'])}</a>
          <figcaption><span class="micro">{meta['date']}</span><strong>{meta['title']}</strong><a href="gallery.html#{album}">Album ↗</a></figcaption></figure>""")
    body = f"""<header class="squad-banner"><div class="frame"><p class="micro flag">Minerva FC / Tokyo</p><h1>The squad</h1></div>
      <figure>{shot(CUP,"minerva3","The seven Minervans at the MATCH Tokyo Cup",priority=True,sizes="100vw")}</figure></header>
      <section class="frame block"><div class="spread"><h2>Team sheets</h2><p>Minervans from across the world, playing together in Tokyo. Here are the teams who took the pitch this season.</p></div>
      <div class="team-grid">{''.join(portraits)}</div></section>"""
    if SHOW_NAMES:
        players = []
        for player in SQUAD:
            name = escape(player["first"] + " " + player["last"])
            detail = " · ".join(str(player[k]) for k in ("num","nick","pos","tag","role") if player.get(k))
            picture = f'<img src="{escape(player["photo"])}" alt="" loading="lazy">' if player.get("photo") else ""
            players.append(f'<li>{picture}<strong>{name}</strong><span>{escape(detail)}</span></li>')
        body += f'<section class="frame block">{section_head("Players")}<ul class="roster">{"".join(players)}</ul></section>'
    body += f"""<section class="frame block compact">{section_head('Around the team')}<div class="crew">
      <div><p class="micro">Club partner</p><h3>Matthew Chadwell</h3><p>Founder of <a href="{LINKS['matchtokyo']}">MATCH Tokyo</a>. Connects the club with pitches and opponents around the city.</p></div>
      <div><p class="micro">Photography</p><h3>Molly Shiroishi</h3><p>Behind the lens at Yoyogi Park. <a href="https://www.instagram.com/mshiroishi/">@mshiroishi ↗</a></p></div></div></section>
      <section class="recruit"><div class="frame"><h2>Join the team.</h2>{button("Come and play","join.html")}</div></section>"""
    page("squad.html","The squad","Meet the Minervans playing in Tokyo.",body,viewer=True)


def club_page():
    milestones = [("Buenos Aires","Where it began","M27s and M29s played together and took on teams from outside the university."),
                  ("18 Sep 2026","First game in Tokyo","Eight Minervans faced local players in Shinagawa. MATCH Tokyo covered the pitch."),
                  ("01 Oct 2026","Official Student Initiative","The club launched on the Minerva Community Portal."),
                  ("09 Oct 2026","Tennozu Park","Ten Minervans played 11-a-side with a Cameroonian XI and Tokyo residents."),
                  ("23 Oct 2026","Yoyogi Park","A Friday game near Shibuya brought the club together with local players."),
                  ("23 Nov 2026","The Tokyo Cup","Seven Minervans took part in the five-a-side tournament and beat Temple University Japan."),
                  ("Up next","A league and a first kit","The squad is working toward training, more university friendlies and taking the club to the next city.")]
    rows = "".join(f'<li><span class="micro">{date}</span><div><h3>{title}</h3><p>{desc}</p></div></li>' for date,title,desc in milestones)
    body = f"""<header class="frame origin"><div><p class="micro flag">The club</p><h1>From Buenos Aires<br><em>to Tokyo.</em></h1>
      <p>Every semester, Minerva students move to a new city. We meet ours on the football pitch.</p></div><figure>{shot(YOYOGI,"dsc03347","Two players catching up at Yoyogi Park",priority=True)}<figcaption>Yoyogi Park · Molly Shiroishi</figcaption></figure></header>
      <section class="quote-band"><div class="frame"><blockquote>“{QUOTE[0]}”</blockquote><cite>{QUOTE[1]}, after the Tennozu game</cite></div></section>
      <dl class="frame tally"><div><dt>Tokyo games played</dt><dd>{sum(1 for game in MATCHES if not game.get('off'))}</dd></div><div><dt>Minervans and locals across our games</dt><dd>55+</dd></div><div><dt>Teams at the Tokyo Cup</dt><dd>7+</dd></div></dl>
      <section class="frame block history"><div><p class="micro flag">Club history</p><h2>The story<br>so far.</h2><p>Mixed teams, all classes and every level. Anyone at Minerva can play or come along to watch.</p></div><ol>{rows}</ol></section>
      <section class="frame block compact partner"><div><p class="micro flag">Our partner</p><h2>MATCH Tokyo</h2></div><div><p>From our first pitch in Shinagawa to the five-a-side cup, Matthew Chadwell and MATCH Tokyo have found us opponents and helped cover pitch costs.</p>{button("Meet MATCH Tokyo",LINKS["matchtokyo"],"text-link")}</div></section>
      <section class="recruit"><div class="frame"><h2>Wear the crest.</h2>{button("Club brand library","brand/")}</div></section>"""
    page("club.html","The club","The story of Minerva FC, from Buenos Aires to Tokyo.",body)


def join_page():
    facts = [("When","Fridays, 1–3pm","Most weeks, plus occasional weekend and holiday tournaments."),
             ("Where","Around Tokyo","Often Tennozu Park. The group confirms the pitch before each game."),
             ("Cost","Around ¥1,000","MATCH Tokyo subsidises games. Some are free. Check the post for that week."),
             ("Kit","Boots or trainers","Bring water. Turf shoes or boots work best, and trainers are welcome.")]
    faqs = [("Do I need to be good?","Every level is welcome. Our mixed teams include competitive players, beginners and people who come along to watch."),
            ("How do I sign up?","React to the poll in the Telegram group so the organisers can count you in."),
            ("Who do we play against?","Local residents, international players and other universities through MATCH Tokyo."),
            ("Can someone outside Minerva play?","MATCH Tokyo sometimes brings in other players to fill the teams. Ask in the Telegram group."),
            ("What if I need to cancel?","Tell the group as early as possible. The pitch is booked for a set number of players and late cancellations can mean fees."),
            ("Can I opt out of photos?","Yes. Tell the organisers before the game so they can keep you out of the photos.")]
    body = f"""<header class="join-spread frame"><div><p class="micro flag">Minerva FC / Registration</p><h1>See you<br>on <em>Friday.</em></h1><p>Any Minervan. Any level. Join the group and put your name down for the next game.</p>{button("Join the Telegram group",LINKS["telegram"])}<a class="underlink" href="{LINKS['community']}">Community Portal ↗</a></div>
      <figure>{shot(YOYOGI,"dsc03266","Two players smiling on the touchline",priority=True)}<figcaption>Yoyogi Park · Molly Shiroishi</figcaption></figure></header>
      <section class="frame block compact"><div class="facts">{"".join(f'<section><span class="micro">{k}</span><h2>{v}</h2><p>{d}</p></section>' for k,v,d in facts)}</div></section>
      <section class="frame block faq"><h2>Before<br>kick-off.</h2><div>{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)}</div></section>"""
    page("join.html","Join the club","Game times, pitches, costs and how to join Minerva FC.",body)


def search_index():
    entries = [{"title":label, "type":"Club", "url":url, "terms":""} for url,label in NAV+[("join.html","Join the club"),("brand/","Brand library")]]
    entries.extend({"title":n["title"],"type":n["tag"],"url":f"news/{n['slug']}.html","terms":n["dek"]} for n in NEWS)
    entries.extend({"title":a["title"],"type":"Photo album","url":f"gallery.html#{slug}","terms":a["date"]+" "+a["place"]} for slug,a in SETS.items())
    entries.append({"title":"Film room","type":"Video","url":"gallery.html#video","terms":"chant warmup huddle cup highlights"})
    (ROOT/"js/search-index.json").write_text(json.dumps(entries, ensure_ascii=False, indent=2)+"\n")


if __name__ == "__main__":
    home()
    news_page()
    article_pages()
    matches_page()
    gallery_page()
    squad_page()
    club_page()
    join_page()
    search_index()
