"""Builds the site from tools/content.py.

    python tools/build.py          write every page
    python tools/build.py --check  fail if a page on disk differs from what content.py produces (used in CI)

Only the standard library is used, so CI needs nothing installed. Images are prepared separately by tools/images.py.
"""

import hashlib
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
IMAGES = json.loads((ASSETS / "img" / "manifest.json").read_text(encoding="utf-8"))
PROJECTS = {p["slug"]: p for p in C.PROJECTS}
FEATURED = ["docflow", "sba", "jlpt"]
GRID = ["runescan", "memoforge", "rti"]
MINI = {"runescan": (0, 2), "memoforge": (0, 1), "rti": (0, 3), "docflow": (1, 4)}


def t(value, lang):
    return value[lang] if isinstance(value, dict) else value


def attr(text):
    """Plain text for an attribute: tags dropped, entities decoded once, then escaped."""
    return html.escape(html.unescape(re.sub(r"<[^>]+>", "", text)), quote=True)


def asset_hash(name):
    return hashlib.sha256((ASSETS / name).read_bytes()).hexdigest()[:10]


def updated(lang):
    d = date.fromisoformat(C.UPDATED)
    if lang == "ja":
        return f"{d.year}年{d.month}月{d.day}日"
    return f"{d.day} {d.strftime('%B')} {d.year}"


def tests_total():
    return sum(C.TESTS.values())


def fill(text, slug=None):
    return text.replace("{tests}", str(C.TESTS[slug] if slug else tests_total()))


def has_demo(p):
    return bool(p.get("demo")) and (p["slug"] != "docflow" or C.DOCFLOW_LIVE)


def has_image(name):
    return name in IMAGES


# ---------------------------------------------------------------------------------------------------------------
# Paths. Pages live at "" (home) and "work/<slug>/", with the Japanese copies under "ja/". Links are relative, so
# the site works the same from GitHub Pages' sub-path, from any other host, and from a local file server.


def out_path(lang, page):
    return ("ja/" if lang == "ja" else "") + page


def rel(from_page, to_page):
    depth = from_page.count("/")
    return "../" * depth + to_page or "./"


def url(lang, page):
    return f"{C.SITE}/{out_path(lang, page)}"


# ---------------------------------------------------------------------------------------------------------------
# Small pieces

ICONS = {
    "sun": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.6 4.6l1.6 1.6M17.8 17.8l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.6 19.4l1.6-1.6M17.8 6.2l1.6-1.6"/></svg>',
    "moon": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.2 14.6A8.3 8.3 0 0 1 9.4 3.8a8.3 8.3 0 1 0 10.8 10.8Z"/></svg>',
    "menu": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "down": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "arrow": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "out": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 16 16 8M9 8h7v7"/></svg>',
    "back": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
    "file": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg>',
    "github": '<svg class="icon fill" viewBox="0 0 24 24" width="1em" height="1em" fill="currentColor" aria-hidden="true"><path d="M12 2.2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.8c-2.8.6-3.4-1.2-3.4-1.2-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A10 10 0 0 0 12 2.2Z"/></svg>',
    "linkedin": '<svg class="icon fill" viewBox="0 0 24 24" width="1em" height="1em" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>',
    "mail": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg>',
    "phone": '<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/></svg>',
}


def icon(name):
    return ICONS[name]


def ext(href, text, cls="", extra=""):
    return f'<a href="{href}" class="{cls}" rel="noopener"{extra}>{text}</a>'


def img(name, alt, page, cls="", sizes="100vw", eager=False):
    w, h = IMAGES[name]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{rel(page, f"assets/img/{name}.webp")}" width="{w}" height="{h}" alt="{attr(alt)}" '
            f'class="{cls}" decoding="async" {loading} sizes="{sizes}">')


def chips(items):
    return '<ul class="chips">' + "".join(f"<li>{html.escape(i)}</li>" for i in items) + "</ul>"


def fmt(v, chart):
    d = chart.get("decimals", 0)
    return f"{v:.{d}f}{chart['unit']}"


def bars(chart, lang, rows=None, compact=False):
    """Horizontal bars as HTML: text stays its real size at any width, and each bar has a tooltip and focus."""
    idx = rows if rows is not None else range(len(chart["rows"]))
    ref = chart.get("ref")
    out = [f'<ul class="bars{" compact" if compact else ""}"' + (f' style="--ref:{ref[0] / chart["max"] * 100:.2f}%"' if ref and not compact else "") + ">"]
    for i in idx:
        label, value, note = chart["rows"][i]
        hi = " hi" if i == chart.get("hi") else ""
        tip = f"{t(label, lang)}: {fmt(value, chart)} · {t(note, lang)}"
        hover = "" if compact else f' tabindex="0" data-tip="{attr(tip)}"'
        out.append(
            f'<li class="bar{hi}"{hover}><span class="bar-label">{t(label, lang)}</span>'
            f'<span class="bar-track"><span class="bar-area"><span class="bar-fill" style="--v:{value / chart["max"] * 100:.2f}%"></span></span>'
            f'<span class="bar-val">{fmt(value, chart)}</span></span></li>')
    out.append("</ul>")
    return "".join(out)


def columns(chart, lang):
    """Vertical bars for the SBA tenths: the bar is the actual rate, the tick the predicted one."""
    mx = chart["max"]
    ticks = "".join(f'<span style="--y:{v / mx * 100:.2f}%">{v}%</span>' for v in range(0, int(mx) + 1, 2))
    cols = []
    for i, (label, value, note) in enumerate(chart["rows"]):
        pred = float(re.search(r"[\d.]+", t(note, "en")).group())
        hi = " hi" if i == len(chart["rows"]) - 1 else ""
        tip = f"{'十分位' if lang == 'ja' else 'Tenth'} {label}: {'実際' if lang == 'ja' else 'actual'} {fmt(value, chart)} · {t(note, lang)}"
        val = f'<span class="col-val">{fmt(value, chart)}</span>' if hi else ""
        cols.append(
            f'<li class="col{hi}" tabindex="0" data-tip="{attr(tip)}"><span class="col-bar" style="--v:{value / mx * 100:.2f}%">{val}</span>'
            f'<span class="col-pred" style="--p:{pred / mx * 100:.2f}%"></span><span class="col-x">{label}</span></li>')
    legend = (f'<p class="legend"><span class="key key-bar"></span>{"実際の貸し倒れ率" if lang == "ja" else "Actual rate"}'
              f'<span class="key key-tick"></span>{"モデルの予測" if lang == "ja" else "Predicted by the model"}</p>')
    axis = "安全 → 高リスク" if lang == "ja" else "Safest tenth → riskiest tenth"
    return (f'{legend}<div class="cols-wrap"><div class="cols-y" aria-hidden="true">{ticks}</div>'
            f'<ul class="cols">{"".join(cols)}</ul></div><p class="cols-axis">{axis}</p>')


def chart_table(chart, lang):
    head = ("<tr><th>" + ("項目" if lang == "ja" else "Setup") + "</th><th>" + ("値" if lang == "ja" else "Value")
            + "</th><th>" + ("メモ" if lang == "ja" else "Note") + "</th></tr>")
    body = "".join(f"<tr><td>{t(label, lang)}</td><td>{fmt(v, chart)}</td><td>{t(n, lang)}</td></tr>"
                   for label, v, n in chart["rows"])
    return (f'<details class="as-table"><summary>{t(C.UI["table"], lang)}</summary>'
            f'<div class="table-scroll"><table>{head}{body}</table></div></details>')


def figure(chart, lang, compact=False, rows=None, table=True):
    plot = columns(chart, lang) if chart.get("vertical") else bars(chart, lang, rows=rows, compact=compact)
    note = f'<p class="chart-note"><span class="ref-key"></span>{t(chart["ref"][1], lang)}</p>' if chart.get("ref") and not compact else ""
    return (f'<figure class="chart{" compact" if compact else ""}"><figcaption>{t(chart["title"], lang)}</figcaption>'
            f'{plot}{note}{chart_table(chart, lang) if table else ""}</figure>')


# ---------------------------------------------------------------------------------------------------------------
# Page frame


def head(lang, page, title, description, extra=""):
    other = "en" if lang == "ja" else "ja"
    css, js, desk = asset_hash("desk.css"), asset_hash("site.js"), asset_hash("desk.js")
    root = rel(out_path(lang, page), "")
    og = "og-ja.png" if lang == "ja" else "og.png"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{attr(description)}">
<link rel="canonical" href="{url(lang, page)}">
<link rel="alternate" hreflang="en" href="{url('en', page)}">
<link rel="alternate" hreflang="ja" href="{url('ja', page)}">
<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<meta property="og:type" content="{'profile' if not page else 'article'}">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(description)}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{C.SITE}/assets/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'ja_JP' if lang == 'ja' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ja' else 'ja_JP'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f3d35" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0d1614" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/familjen-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/desk.css?v={css}">
<script>document.documentElement.classList.add("js");try{{var m=localStorage.getItem("theme");document.documentElement.dataset.theme=m||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light")}}catch(e){{}}</script>
<script src="{root}assets/site.js?v={js}" defer></script>
<script src="{root}assets/desk.js?v={desk}" defer></script>
{extra}</head>
<body>
<a class="skip" href="#main">{t(C.UI["skip"], lang)}</a>
""", other


def topbar(lang, page):
    here = out_path(lang, page)
    other = "en" if lang == "ja" else "ja"
    home = rel(here, out_path(lang, ""))
    links = [("work", "nav_work"), ("experience", "nav_experience"), ("skills", "nav_skills"),
             ("credentials", "nav_credentials"), ("contact", "nav_contact")]
    nav = "".join(f'<a href="{home}#{a}">{t(C.UI[k], lang)}</a>' for a, k in links)
    cvs = "".join(
        f'<a href="{rel(here, "assets/cv/" + c["file"])}" class="cv-item" download><span class="cv-icon">{icon("file")}</span>'
        f'<span><b>{t(c["name"], lang)}</b><small>{t(c["note"], lang)}</small></span></a>' for c in C.CVS)
    return f"""<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{home}" aria-label="{attr(t(C.NAME, lang))}"><span class="mark" aria-hidden="true">AS</span><span class="brand-name">Arnav Sinha</span></a>
    <nav class="nav" id="nav" aria-label="{'メイン' if lang == 'ja' else 'Main'}">{nav}</nav>
    <div class="actions">
      <a class="lang" href="{rel(here, out_path(other, page))}" hreflang="{other}" lang="{other}" title="{attr(t(C.UI['lang_switch_label'], lang))}">{t(C.UI["lang_switch"], lang)}</a>
      <button id="lamp" type="button" aria-pressed="false">{t(C.DESK["lamp"], lang)}</button>
      <details class="pop cv-menu">
        <summary class="btn btn-sm">{t(C.UI["cv"], lang)}{icon("down")}</summary>
        <div class="pop-body"><p class="pop-title">{t(C.UI["cv_title"], lang)}</p>{cvs}<p class="pop-note">{t(C.UI["cv_note"], lang)} <a href="{rel(here, "resume.txt")}">{t(C.UI["cv_text"], lang)}</a></p></div>
      </details>
      <button class="icon-btn menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{attr(t(C.UI['menu'], lang))}">{icon("menu")}</button>
    </div>
  </div>
</header>
"""


def footer(lang, page):
    here = out_path(lang, page)
    made = ("HTML、CSS、少しのJavaScriptだけで作り、1つのPythonファイルから生成しています。フレームワーク、アクセス解析、Cookieは"
            "使っていません。" if lang == "ja" else
            "Plain HTML, CSS and a little JavaScript, generated from one Python file. No frameworks, analytics or cookies.")
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <p>© {date.fromisoformat(C.UPDATED).year} Arnav Sinha. {made}</p>
    <p>{ext(f"{C.GITHUB}/arnav-portfolio", "GitHub" if lang == "en" else "ソースコード")} · <a href="{rel(here, "resume.txt")}">{t(C.UI["cv_text"], lang)}</a> · {t(C.UI["updated"], lang)} {updated(lang)} · <a href="{rel(here, out_path("ja" if lang == "en" else "en", page))}">{t(C.UI["lang_switch"], lang)}</a></p>
  </div>
</footer>
</body>
</html>
"""


def section_head(key, lang, num=None):
    title, lede = C.SECTIONS[key]
    n = f'<span class="sec-num">{num}</span>' if num else ""
    lede_html = f'<p class="sec-lede">{t(lede, lang)}</p>' if lede else ""
    return f'<div class="sec-head">{n}<h2 id="{key}-title">{t(title, lang)}</h2>{lede_html}</div>'


# ---------------------------------------------------------------------------------------------------------------
# Home


def hero(lang, page):
    p = out_path(lang, page)
    facts = "".join(f"<div><dt>{t(k, lang)}</dt><dd>{t(v, lang)}</dd></div>" for k, v in C.HERO["facts"])
    kana = '<p class="kana" lang="ja">アルナブ・シンハ</p>' if lang == "ja" else ""
    default_cv = C.CVS[0]["file"]
    return f"""<section class="hero wrap" aria-labelledby="hero-name">
  <div class="hero-text">
    <p class="eyebrow"><span class="avail" aria-hidden="true"></span>{t(C.HERO["eyebrow"], lang)}</p>
    {kana}<h1 id="hero-name" class="name">Arnav Sinha</h1>
    <p class="lede">{t(C.HERO["lede"], lang)}</p>
    <p class="sub">{t(C.HERO["sub"], lang)}</p>
    <div class="cta">
      <a class="btn btn-primary" href="{rel(p, "assets/cv/" + default_cv)}" download>{icon("file")}{'履歴書（PDF）' if lang == 'ja' else 'Download CV'}</a>
      <a class="btn" href="#work">{'プロジェクトを見る' if lang == 'ja' else 'See the work'}{icon("arrow")}</a>
      <span class="socials">
        {ext(C.GITHUB, icon("github"), "icon-btn", ' aria-label="GitHub"')}
        {ext(C.LINKEDIN, icon("linkedin"), "icon-btn", ' aria-label="LinkedIn"')}
        <a class="icon-btn" href="mailto:{C.EMAIL}" aria-label="{'メール' if lang == 'ja' else 'Email'}">{icon("mail")}</a>
      </span>
    </div>
  </div>
  <div class="hero-side">
    <div class="portrait">{img("arnav", "Arnav Sinha", p, "portrait-img", "(max-width: 860px) 60vw, 340px", eager=True)}</div>
    <dl class="facts">{facts}</dl>
  </div>
</section>
"""


def proof(lang, page):
    p = out_path(lang, page)
    tiles = []
    for x in C.PROOF:
        proj = PROJECTS[x["project"]]
        tiles.append(
            f'<li class="proof-item"><p class="proof-v">{x["value"]}</p><p class="proof-l">{t(x["label"], lang)}</p>'
            f'<p class="proof-links"><a href="{rel(p, out_path(lang, "work/" + proj["slug"] + "/"))}">{proj["name"]}{icon("arrow")}</a>'
            f'{ext(x["href"], t(C.UI["evidence"], lang) + icon("out"), "muted-link")}</p></li>')
    return f"""<section class="proof wrap" aria-label="{'主な結果' if lang == 'ja' else 'Results'}">
  <ul class="proof-grid">{''.join(tiles)}</ul>
  <p class="proof-note">{fill(t(C.PROOF_NOTE, lang))}</p>
</section>
"""


def project_links(p, lang, page, case=True):
    here = out_path(lang, page)
    out = []
    if has_demo(p):
        label = C.UI["replay"] if p["slug"] == "docflow" else C.UI["live"]
        out.append(ext(p["demo"], t(label, lang) + icon("out"), "btn btn-primary"))
    if case:
        out.append(f'<a class="btn" href="{rel(here, out_path(lang, "work/" + p["slug"] + "/"))}">{t(C.UI["case"], lang)}{icon("arrow")}</a>')
    out.append(ext(p["code"], icon("github") + t(C.UI["code"], lang), "btn btn-ghost"))
    return '<div class="links">' + "".join(out) + "</div>"


def mini_stats(p, lang, n=3):
    items = "".join(f'<li><b>{fill(v, p["slug"])}</b><span>{t(lbl, lang)}</span></li>' for v, lbl in p["stats"][:n])
    return f'<ul class="mini-stats">{items}</ul>'


def featured(p, lang, page):
    here = out_path(lang, page)
    media_name = p.get("media", {}).get("img")
    if media_name and has_image(media_name):
        media = (f'<a class="shot" href="{rel(here, out_path(lang, "work/" + p["slug"] + "/"))}" tabindex="-1" aria-hidden="true">'
                 f'{img(media_name, t(p["media"]["alt"], lang), here, "", "(max-width: 860px) 100vw, 600px")}</a>')
    else:
        media = f'<div class="shot shot-chart">{figure(p["chart"], lang, compact=True, rows=MINI.get(p["slug"]), table=False)}</div>'
    return f"""<article class="feature" id="p-{p['slug']}">
  <div class="feature-media">{media}</div>
  <div class="feature-text">
    <p class="kicker">{t(p['kicker'], lang)} <span>· {t(p['year'], lang)}</span></p>
    <h3><a href="{rel(here, out_path(lang, 'work/' + p['slug'] + '/'))}">{p['name']}</a></h3>
    <p class="tagline">{t(p['tagline'], lang)}</p>
    {mini_stats(p, lang)}
    {chips(p['stack'][:7])}
    {project_links(p, lang, page)}
  </div>
</article>
"""


def card(p, lang, page):
    here = out_path(lang, page)
    case = rel(here, out_path(lang, "work/" + p["slug"] + "/"))
    return f"""<article class="card" id="p-{p['slug']}">
  {figure(p['chart'], lang, compact=True, rows=MINI[p['slug']], table=False)}
  <p class="kicker">{t(p['kicker'], lang)}</p>
  <h3><a href="{case}" class="stretch">{p['name']}</a></h3>
  <p>{t(p['summary'], lang)}</p>
  {chips(p['stack'][:5])}
  <div class="card-links"><a href="{case}">{t(C.UI['case'], lang)}{icon('arrow')}</a>{ext(p['code'], t(C.UI['code'], lang) + icon('out'), 'muted-link')}</div>
</article>
"""


def more_work(lang):
    rows = []
    for m in C.MORE_WORK:
        link = ext(m["href"], t(C.UI["code"], lang) + icon("out"), "muted-link") if m.get("href") else f'<span class="muted">{t(C.UI["private"], lang)}</span>'
        rows.append(f'<li><h4>{t(m["name"], lang)}</h4><p>{t(m["what"], lang)}</p>{link}</li>')
    return f'<div class="more"><h3 class="more-title">{t(C.SECTIONS["more"][0], lang)}</h3><ul class="more-list">{"".join(rows)}</ul></div>'


def work_lede(lang):
    live = [PROJECTS[s]["name"] for s in FEATURED + GRID if has_demo(PROJECTS[s])]
    names = "、".join(live) if lang == "ja" else (", ".join(live[:-1]) + " and " + live[-1] if len(live) > 1 else live[0])
    if lang == "ja":
        return f"6つのプロジェクトです。{names}はブラウザで試せます。"
    return f"Six projects. {names} can be tried in a browser."


def work(lang, page):
    feats = "".join(featured(PROJECTS[s], lang, page) for s in FEATURED)
    cards = "".join(card(PROJECTS[s], lang, page) for s in GRID)
    return f"""<section class="sec wrap" id="work" aria-labelledby="work-title">
  {section_head("work", lang, "01").replace("{work_lede}", work_lede(lang))}
  <div class="features">{feats}</div>
  <div class="cards">{cards}</div>
  {more_work(lang)}
</section>
"""


def about(lang):
    paras = "".join(f"<p>{t(x, lang)}</p>" for x in C.ABOUT)
    return f"""<section class="sec wrap" id="about" aria-labelledby="about-title">
  {section_head("about", lang, "02")}
  <div class="prose about">{paras}</div>
</section>
"""


def experience(lang, page):
    items = []
    for e in C.EXPERIENCE:
        pts = "".join(f"<li>{t(x, lang)}</li>" for x in e["points"])
        items.append(f'<li class="xp"><div class="xp-when">{t(e["when"], lang)}</div><div class="xp-body">'
                     f'<h3>{e["org"]}</h3><p class="xp-role">{t(e["role"], lang)}</p><ul>{pts}</ul></div></li>')
    return f"""<section class="sec wrap" id="experience" aria-labelledby="experience-title">
  {section_head("experience", lang, "03")}
  <ol class="xps">{''.join(items)}</ol>
</section>
"""


def skills(lang, page):
    here = out_path(lang, page)
    head_cells = "".join(
        f'<th scope="col"><a href="{rel(here, out_path(lang, "work/" + s + "/"))}">{PROJECTS[s]["name"]}</a></th>' for s in C.SKILL_PROJECTS)
    rows = []
    for name, used in C.SKILLS:
        used = used.split()
        cells = "".join(
            f'<td>{"<span class=dot></span><span class=sr>" + ("使用" if lang == "ja" else "used") + "</span>" if s in used else ""}</td>'
            for s in C.SKILL_PROJECTS)
        rows.append(f'<tr><th scope="row">{t(name, lang)}</th>{cells}</tr>')
    corner = "スキル" if lang == "ja" else "Skill"
    return f"""<section class="sec wrap" id="skills" aria-labelledby="skills-title">
  {section_head("skills", lang, "04")}
  <div class="table-scroll matrix-wrap"><table class="matrix"><thead><tr><th scope="col">{corner}</th>{head_cells}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
  <p class="also">{t(C.SKILLS_ALSO, lang)}</p>
</section>
"""


def credentials(lang, page):
    here = out_path(lang, page)
    certs = []
    for c in C.CERTS:
        links = [f'<a href="{rel(here, "assets/img/" + c["img"] + "-full.webp")}">{t(C.UI["view"], lang)}{icon("out")}</a>']
        if c.get("href"):
            links.append(ext(c["href"], t(C.UI["verify"], lang) + icon("out")))
        note = f'<p class="cert-note">{c["note"]}</p>' if c.get("note") else ""
        certs.append(
            f'<li class="cert"><div class="cert-img">{img(c["img"], t(c["name"], lang), here, "", "(max-width: 700px) 100vw, 360px")}</div>'
            f'<div class="cert-body"><p class="kicker">{t(c["issuer"], lang)}</p><h3>{t(c["name"], lang)}</h3>'
            f'<p class="cert-when">{t(c["when"], lang)}</p>{note}<p class="cert-links">{"".join(links)}</p></div></li>')
    more = "".join(f"<li>{t(x, lang)}</li>" for x in C.CERTS_MORE)
    ach = "".join(
        (f'<li class="ach">' + (f'<a href="{a["href"]}" rel="noopener">' if a.get("href") else "<div>")
         + f'<b>{a["value"]}</b><span>{t(a["label"], lang)}</span>' + (icon("out") + "</a>" if a.get("href") else "</div>") + "</li>")
        for a in C.ACHIEVEMENTS)
    return f"""<section class="sec wrap" id="credentials" aria-labelledby="credentials-title">
  {section_head("credentials", lang, "05")}
  <ul class="achs">{ach}</ul>
  <ul class="certs">{''.join(certs)}</ul>
  <ul class="certs-more">{more}</ul>
</section>
"""


def education(lang):
    rows = []
    for e in C.EDUCATION:
        note = f'<p class="edu-note">{t(e["note"], lang)}</p>' if e.get("note") else ""
        rows.append(f'<li><div class="xp-when">{t(e["when"], lang)}</div><div><h3>{t(e["school"], lang)}</h3>'
                    f'<p class="xp-role">{t(e["what"], lang)}</p>{note}</div></li>')
    return f"""<section class="sec wrap" id="education" aria-labelledby="education-title">
  {section_head("education", lang, "06")}
  <ol class="xps edu">{''.join(rows)}</ol>
</section>
"""


def contact(lang):
    copy, done = t(C.UI["copy"], lang), t(C.UI["copied"], lang)
    return f"""<section class="sec wrap contact" id="contact" aria-labelledby="contact-title">
  {section_head("contact", lang, "07")}
  <div class="contact-main">
    <a class="big-mail" href="mailto:{C.EMAIL}">{C.EMAIL}</a>
    <button class="btn btn-sm" type="button" data-copy="{C.EMAIL}" data-done="{attr(done)}">{copy}</button>
  </div>
  <ul class="contact-links">
    <li>{ext(C.LINKEDIN, icon("linkedin") + "LinkedIn", "btn")}</li>
    <li>{ext(C.GITHUB, icon("github") + "GitHub", "btn")}</li>
    <li><a class="btn" href="tel:{C.PHONE.replace(' ', '')}">{icon("phone")}{C.PHONE}</a></li>
  </ul>
</section>
"""


def person_ld():
    data = {
        "@context": "https://schema.org", "@type": "Person", "name": "Arnav Sinha", "url": f"{C.SITE}/",
        "image": f"{C.SITE}/assets/img/arnav.webp", "jobTitle": "AI/ML Engineer", "email": f"mailto:{C.EMAIL}",
        "address": {"@type": "PostalAddress", "addressLocality": "Ghaziabad", "addressCountry": "IN"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Lovely Professional University"},
        "knowsLanguage": ["en", "hi", "ja"],
        "knowsAbout": ["Machine learning", "Large language models", "Document AI", "LLM evaluation", "Credit risk modelling",
                       "Robotic process automation", "Python", "SQL", "TypeScript", "FastAPI"],
        "sameAs": [C.GITHUB, C.LINKEDIN, C.ATCODER, C.LEETCODE],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'


def home(lang):
    import desk  # noqa: PLC0415 (desk.py uses the helpers in this module)
    return desk.home(lang, sys.modules[__name__])


def home_v1(lang):
    page = ""
    top, _ = head(lang, page, t(C.META["title"], lang), t(C.META["description"], lang), person_ld())
    body = (topbar(lang, page) + '<main id="main">' + hero(lang, page) + proof(lang, page) + work(lang, page)
            + about(lang) + experience(lang, page) + skills(lang, page) + credentials(lang, page) + education(lang)
            + contact(lang) + "</main>")
    return top + body + footer(lang, page)


# ---------------------------------------------------------------------------------------------------------------
# Case studies

CASE_HEADS = {
    "problem": {"en": "The problem", "ja": "課題"},
    "built": {"en": "What I built", "ja": "作ったもの"},
    "checked": {"en": "How I tested it", "ja": "評価の方法"},
    "results": {"en": "Results", "ja": "結果"},
    "limits": {"en": "What it can't do yet", "ja": "まだできないこと"},
    "stack": {"en": "Stack", "ja": "使用技術"},
    "gallery": {"en": "More screens", "ja": "その他の画面"},
}


def case(p, lang):
    page = f"work/{p['slug']}/"
    here = out_path(lang, page)
    title = f"{p['name']} · Arnav Sinha"
    top, _ = head(lang, page, title, t(p["summary"], lang), code_ld(p, lang))
    order = [s for s in FEATURED + GRID]
    nxt = PROJECTS[order[(order.index(p["slug"]) + 1) % len(order)]]
    media_name = p.get("media", {}).get("img")
    media = ""
    if media_name and has_image(media_name):
        media = f'<figure class="case-media">{img(media_name, t(p["media"]["alt"], lang), here, "", "(max-width: 1120px) 100vw, 1080px", eager=True)}</figure>'
    stats = "".join(f'<li><b>{fill(v, p["slug"])}</b><span>{t(lbl, lang)}</span></li>' for v, lbl in p["stats"])
    built = "".join(f'<li><h3>{t(a, lang)}</h3><p>{t(b, lang)}</p></li>' for a, b in p["built"])
    paras = lambda key: "".join(f"<p>{t(x, lang)}</p>" for x in p.get(key, []))  # noqa: E731
    results = ""
    if p.get("chart") or p.get("results"):
        chart = figure(p["chart"], lang) if p.get("chart") else ""
        results = f'<section class="case-sec"><h2>{CASE_HEADS["results"][lang]}</h2>{chart}<div class="prose">{paras("results")}</div></section>'
    gallery = ""
    if p.get("gallery"):
        shots = "".join(f'<figure>{img(n, t(a, lang), here, "", "(max-width: 700px) 100vw, 33vw")}<figcaption>{t(a, lang)}</figcaption></figure>'
                        for n, a in p["gallery"] if has_image(n))
        gallery = f'<section class="case-sec"><h2>{CASE_HEADS["gallery"][lang]}</h2><div class="gallery">{shots}</div></section>'
    limits = "".join(f"<li>{t(x, lang)}</li>" for x in p["limits"])
    writeup = ""
    if p.get("writeup"):
        writeup = ext(p["writeup"][0], t(p["writeup"][1], lang) + icon("out"), "btn btn-ghost")
    body = f"""{topbar(lang, page)}<main id="main" class="case">
  <div class="wrap">
    <p class="crumb"><a href="{rel(here, out_path(lang, ''))}#work">{icon('back')}{t(C.UI['all_work'], lang)}</a></p>
    <header class="case-head">
      <p class="kicker">{t(p['kicker'], lang)} <span>· {t(p['year'], lang)}</span></p>
      <h1>{p['name']}</h1>
      <p class="tagline">{t(p['tagline'], lang)}</p>
      <div class="links">{project_links(p, lang, page, case=False)[len('<div class="links">'):-len('</div>')]}{writeup}</div>
    </header>
    {media}
    <ul class="case-stats">{stats}</ul>
    <div class="case-body">
      <section class="case-sec"><h2>{CASE_HEADS['problem'][lang]}</h2><div class="prose">{paras('problem')}</div></section>
      <section class="case-sec"><h2>{CASE_HEADS['built'][lang]}</h2><ol class="steps">{built}</ol></section>
      <section class="case-sec"><h2>{CASE_HEADS['checked'][lang]}</h2><div class="prose">{paras('checked')}</div></section>
      {results}
      {gallery}
      <section class="case-sec"><h2>{CASE_HEADS['limits'][lang]}</h2><ul class="limits">{limits}</ul></section>
      <section class="case-sec"><h2>{CASE_HEADS['stack'][lang]}</h2>{chips(p['stack'])}</section>
    </div>
    <a class="next" href="{rel(here, out_path(lang, 'work/' + nxt['slug'] + '/'))}"><span class="kicker">{t(C.UI['next'], lang)}</span><b>{nxt['name']}</b><span>{t(nxt['tagline'], lang)}</span>{icon('arrow')}</a>
  </div>
</main>
"""
    return top + body + footer(lang, page)


def code_ld(p, lang):
    data = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": p["name"],
            "description": re.sub(r"<[^>]+>", "", t(p["summary"], lang)), "codeRepository": p["code"],
            "author": {"@type": "Person", "name": "Arnav Sinha", "url": f"{C.SITE}/"}, "inLanguage": lang}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'


# ---------------------------------------------------------------------------------------------------------------
# Other files


def not_found():
    page = "404.html"
    top, _ = head("en", "", "Page not found · Arnav Sinha", "This page doesn't exist.")
    top = top.replace(f'<link rel="canonical" href="{url("en", "")}">\n', "")
    # 404.html is served from any depth, so its links must be absolute.
    top = re.sub(r'(href|src)="(?:\./|\.\./)*assets/', rf'\1="/{C.SITE.split("/", 3)[3]}/assets/', top)
    base = "/" + C.SITE.split("/", 3)[3] + "/"
    return top + f"""<main id="main" class="wrap notfound">
  <p class="kicker">404</p>
  <h1>This page doesn't exist.</h1>
  <p lang="ja">お探しのページは見つかりませんでした。</p>
  <p class="links"><a class="btn btn-primary" href="{base}">Home</a><a class="btn" href="{base}ja/">日本語のトップ</a></p>
</main>
</body>
</html>
"""


def sitemap():
    pages = [""] + [f"work/{s}/" for s in FEATURED + GRID]
    rows = []
    for page in pages:
        for lang in ("en", "ja"):
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(x, page)}"/>' for x in ("en", "ja"))
            rows.append(f"<url><loc>{url(lang, page)}</loc><lastmod>{C.UPDATED}</lastmod>{alts}</url>")
    rows.append(f"<url><loc>{C.SITE}/resume.txt</loc><lastmod>{C.UPDATED}</lastmod></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


def plain(text):
    """Content strings carry a little HTML (links, code, bold); the text CV needs only the words."""
    return html.unescape(re.sub(r"<[^>]+>", "", text)).strip()


def resume_txt():
    """The CV as plain text, from the same content as the pages, for anyone (or any parser) that wants just the facts."""
    en = lambda v: plain(t(v, "en"))  # noqa: E731
    lines = [en(C.NAME), en(C.HERO["eyebrow"]), "", en(C.HERO["lede"]), en(C.HERO["sub"]), "",
             f"Email: {C.EMAIL}", f"Portfolio: {C.SITE}/", f"GitHub: {C.GITHUB}", f"LinkedIn: {C.LINKEDIN}"]
    lines += [f"{en(k)}: {en(v)}" for k, v in C.HERO["facts"]]
    lines += ["", "PROJECTS"]
    for slug in FEATURED + GRID:
        pr = PROJECTS[slug]
        lines += ["", f"{pr['name']} ({en(pr['year'])}): {en(pr['tagline'])}"]
        lines += [f"  - {fill(v, slug)} {en(label)}" for v, label in pr["stats"]]
        lines.append("  Stack: " + ", ".join(pr["stack"]))
        lines.append(f"  Code: {pr['code']}" + (f" · Live: {pr['demo']}" if has_demo(pr) else ""))
        lines.append(f"  Case study: {url('en', 'work/' + slug + '/')}")
    lines += ["", "EXPERIENCE"]
    for job in C.EXPERIENCE:
        lines += ["", f"{job['org']}, {en(job['role'])} ({en(job['when'])})"] + [f"  - {en(x)}" for x in job["points"]]
    lines += ["", "SKILLS", ""] + [f"  - {en(name)}" for name, _ in C.SKILLS] + [en(C.SKILLS_ALSO)]
    lines += ["", "CERTIFICATIONS", ""] + [f"  - {en(c['name'])}, {en(c['issuer'])}" for c in C.CERTS]
    lines += ["", "ACHIEVEMENTS", ""] + [f"  - {a['value']}: {en(a['label'])}" for a in C.ACHIEVEMENTS]
    lines += ["", "EDUCATION", ""] + [f"  - {en(e['school'])}: {en(e['what'])}, {en(e['when'])}" for e in C.EDUCATION]
    lines += ["", f"Updated {C.UPDATED}. PDF versions: " + ", ".join(f"{C.SITE}/assets/cv/{cv['file']}" for cv in C.CVS)]
    return "\n".join(lines) + "\n"


def files():
    out = {}
    for lang in ("en", "ja"):
        out[out_path(lang, "") + "index.html"] = home(lang)
        for p in C.PROJECTS:
            out[out_path(lang, f"work/{p['slug']}/") + "index.html"] = case(p, lang)
    out["404.html"] = not_found()
    out["sitemap.xml"] = sitemap()
    out["robots.txt"] = f"User-agent: *\nAllow: /\nSitemap: {C.SITE}/sitemap.xml\n"
    out["resume.txt"] = resume_txt()
    return out


DESK_SRC = Path("F:/mission-ml/tmp/desk")
DESK_FILES = ["desk.css", "desk.js", "fonts/familjen-grotesk-latin-400-normal.woff2",
              "fonts/familjen-grotesk-latin-700-normal.woff2", "fonts/sometype-mono-latin-500-normal.woff2",
              "fonts/OFL-familjen-grotesk.txt", "fonts/OFL-sometype-mono.txt", "clips/docflow.mp4",
              "clips/docflow-poster.webp", "clips/sba.mp4", "clips/sba-poster.webp", "clips/jlpt.mp4",
              "clips/jlpt-poster.webp"]


def copy_desk():
    """desk.css, desk.js, fonts and clips are made in a working folder; copy them in when it's there."""
    if not DESK_SRC.exists():
        return
    for name in DESK_FILES:
        src, dst = DESK_SRC / name, ASSETS / name
        if src.exists() and (not dst.exists() or src.read_bytes() != dst.read_bytes()):
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(src.read_bytes())


def main():
    check = "--check" in sys.argv
    if not check:
        copy_desk()
    stale = []
    pages = files()
    for name, text in pages.items():
        path = ROOT / name
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    if check and stale:
        print("Out of date, run python tools/build.py:", *stale, sep="\n  ")
        sys.exit(1)
    print("checked" if check else "built", len(pages), "files")


if __name__ == "__main__":
    main()
