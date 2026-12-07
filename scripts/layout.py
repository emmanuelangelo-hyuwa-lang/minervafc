"""Common masthead, navigation dialogs and colophon for both site generators."""

LINKS = {
    "instagram": "https://www.instagram.com/_minervafc/",
    "telegram": "https://t.me/+DzLqBHH04WA5MmZk",
    "community": "https://community.minerva.edu/ventures/114045",
    "matchtokyo": "https://www.matchtokyo.com",
    "matchtokyo_ig": "https://www.instagram.com/match_tokyo/",
}

NAV = [
    ("news.html", "News"), ("matches.html", "Match centre"),
    ("squad.html", "Squad"), ("gallery.html", "Gallery"), ("club.html", "The club"),
]


def navlinks(base, current):
    links = []
    for url, label in NAV:
        active = ' aria-current="page"' if url == current else ""
        links.append(f'<a href="{base}{url}"{active}>{label}</a>')
    return "".join(links)


def header(base, current):
    links = navlinks(base, current)
    return f"""
    <a class="skip" href="#top">Skip to content</a>
    <div class="strap"><div class="frame"><span><i class="japan" aria-hidden="true"></i> Tokyo, Japan</span>
      <span>Minerva University · Student football</span></div></div>
    <header class="mast"><div class="frame">
      <a class="identity" href="{base}index.html" aria-label="Minerva FC home"><img src="{base}pack/logo/svg/mark/minerva-mark-black.svg" width="38" height="44" alt="">Minerva FC</a>
      <nav class="desktopnav" aria-label="Primary">{links}</nav>
      <div class="mast-actions"><button type="button" class="iconbtn" data-open="search-panel" aria-label="Search the site"><i class="lens" aria-hidden="true"></i></button>
      <a class="join-link" href="{base}join.html">Join the club <span aria-hidden="true">↗</span></a>
      <button class="iconbtn mobile-menu" type="button" aria-label="Open navigation" data-open="menu-panel"><i class="menu-lines" aria-hidden="true"></i></button></div>
    </div></header>
    <dialog class="panel" id="menu-panel" aria-labelledby="menu-title">
      <div class="panel-head"><strong id="menu-title">Explore Minerva FC</strong><button type="button" aria-label="Close navigation" data-close>×</button></div>
      <nav class="panel-nav" aria-label="Mobile navigation"><a href="{base}index.html">Home</a>{links}<a href="{base}join.html">Join the club</a><a href="{base}brand/">Brand library</a></nav>
    </dialog>
    <dialog class="panel search-panel" id="search-panel" aria-labelledby="search-title" data-base="{base}">
      <div class="panel-head"><h2 id="search-title">Search the club</h2><button type="button" aria-label="Close search" data-close>×</button></div>
      <label class="searchbox"><i class="lens" aria-hidden="true"></i><input type="search" placeholder="Search matches, places, photos…" aria-label="Search matches, places and photos" autocomplete="off"></label>
      <p class="micro" data-search-status role="status"></p><ul class="search-results"></ul>
    </dialog>"""


def footer(base):
    return f"""
    <footer class="colophon"><div class="frame">
      <div class="foot-top"><a class="foot-name" href="{base}index.html">Minerva FC</a>
      <nav aria-label="Club links">{navlinks(base, "")}<a href="{base}join.html">Join the club</a></nav>
      <nav aria-label="Connect"><a href="{LINKS['telegram']}">Telegram ↗</a><a href="{LINKS['instagram']}">Instagram ↗</a>
      <a href="{LINKS['community']}">Community Portal ↗</a><a href="{base}brand/">Brand library</a></nav></div>
      <div class="fine"><p>Minerva FC is a Student Initiative at Minerva University, not the university’s official team. Photography by Molly Shiroishi, @shiroishi_photo and club members.</p>
      <a href="https://www.hyuwa.dev/">Site by hyuwa.dev ↗</a></div></div></footer>"""
