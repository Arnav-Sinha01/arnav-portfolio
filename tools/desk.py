"""The home page. Each featured project gets one piece you can use: a receipt being checked, the loan risk dots, kanji
stroke order, and the router's results. Numbers come from content.py; the look is in assets/desk.css and desk.js.

build.py calls home(lang, B), where B is the build module, so the page shares its helpers (head, topbar, the section
builders) instead of copying them.
"""

import html
import json
import random
import re
from pathlib import Path

import content as C

TOOLS = Path(__file__).resolve().parent
KANJI = json.loads((TOOLS / "kanji.json").read_text(encoding="utf-8"))["strokes"]
D = C.DESK
NEW_TAB = ' target="_blank" rel="noopener"'

# Simple Icons (CC0) in tools/logos/, keyed by the names used in each project's "stack".
LOGO_FILES = {"Python": "python", "FastAPI": "fastapi", "PostgreSQL": "postgresql", "Ollama": "ollama", "Docker": "docker",
              "DuckDB": "duckdb", "pandas": "pandas", "scikit-learn": "scikitlearn", "React": "react",
              "TypeScript": "typescript", "Vite": "vite"}


GAME_ICONS = {"unity": "M12 2 21 7v10l-9 5-9-5V7zM12 12l9-5M12 12v10M12 12 3 7",
              "csharp": "M9 4 7 20M17 4l-2 16M4 9h16M3 15h16", "worlds": "M4 19 10 5l4 9 3-5 3 10"}


def stroke_icon(d):
    return (f'<svg class="icon" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>')


def logo(name):
    d = re.search(r' d="([^"]+)"', (TOOLS / "logos" / f"{LOGO_FILES[name]}.svg").read_text(encoding="utf-8")).group(1)
    return f'<svg class="icon fill" viewBox="0 0 24 24" width="1em" height="1em" fill="currentColor" aria-hidden="true"><path d="{d}"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def tech(p):
    """The stack entries that have a logo, in the stack's own order."""
    items = "".join(f"<li>{logo(s)}{html.escape(s)}</li>" for s in p["stack"] if s in LOGO_FILES)
    return f'<ul class="tech">{items}</ul>'


def links(B, p, lang, here):
    """The same row under every project: the demo if there is one, how it works, and the code."""
    case = B.rel(here, B.out_path(lang, f"work/{p['slug']}/"))
    out = []
    if B.has_demo(p):
        out.append(f'<a class="key" href="{p["demo"]}"{NEW_TAB}>{B.icon("play")}{B.t(D["try"], lang)}{B.icon("out", "out")}</a>')
    out.append(f'<a class="key line" href="{case}">{B.icon("doc")}{B.t(D["how"], lang)}</a>')
    out.append(f'<a class="key line" href="{p["code"]}"{NEW_TAB}>{B.icon("github")}{B.t(D["code"], lang)}{B.icon("out", "out")}</a>')
    return f'<p class="go">{"".join(out)}</p>'


def clip(B, name, p, lang, here, caption):
    alt = f"{p['name']}: {B.t(caption, lang).rstrip('.。')}"
    aria = B.t(D["open_aria"], lang).replace("{name}", p["name"])
    return (f'<figure class="print" data-play="{esc(B.t(D["play"], lang))}" data-pause="{esc(B.t(D["pause"], lang))}">'
            f'<a class="open" href="{p["demo"]}"{NEW_TAB} aria-label="{esc(aria)}">'
            f'<video muted loop playsinline preload="none" width="1120" height="700" '
            f'poster="{B.rel(here, f"assets/clips/{name}-poster.webp")}" src="{B.rel(here, f"assets/clips/{name}.mp4")}" '
            f'aria-label="{esc(alt)}"></video><span>{B.icon("play")}{B.t(D["open"], lang)}</span></a>'
            f'<figcaption>{B.t(caption, lang)}</figcaption></figure>')


def here_label(lang, label=None):
    return f'<p class="here">{(label or C.DESK["here"])[lang]}</p>'


def hero(B, lang, here):
    cv = B.rel(here, "assets/cv/" + C.CVS[0]["file"])
    photo = B.img("arnav", B.t(C.NAME, lang), here, "", "(max-width: 700px) 60vw, 270px", eager=True)
    yomi = '<p class="yomi">アルナブ・シンハ</p>' if lang == "ja" else ""
    cta = (f'<a class="key" href="#work">{B.icon("south")}{B.t(D["cta_work"], lang)}</a>'
           f'<a class="key line" href="{cv}" download>{B.icon("download")}{B.t(D["cta_cv"], lang)}</a>'
           f'<a class="key line" href="{C.GITHUB}"{NEW_TAB}>{B.icon("github")}GitHub</a>'
           f'<a class="key line" href="{C.LINKEDIN}"{NEW_TAB}>{B.icon("linkedin")}LinkedIn</a>')
    return f"""<section class="hero"><h1 lang="en">Arnav Sinha</h1>
 <div class="paper card-note">{yomi}<p class="lede">{B.t(D["lede"], lang)}</p><p>{B.t(D["sub"], lang)}</p><p class="cta">{cta}</p></div>
 <figure class="photo">{photo}</figure></section>
"""


def nums(B, lang):
    proof = {x["project"]: x for x in C.PROOF}
    tone = ["w", "y", "p", "w"]
    items = "".join(
        f'<li class="{tone[i]}"><b>{proof[slug]["value"]}</b>{B.t(label, lang)}<a href="#{slug}">{B.PROJECTS[slug]["name"]}</a></li>'
        for i, (slug, label) in enumerate(D["nums"]))
    return f'<ul class="nums">{items}</ul>\n'


def docflow(B, lang, here):
    p, d = B.PROJECTS["docflow"], D["docflow"]
    items = "".join(f"<p>{esc(a)}<b>{b}</b></p>" for a, b in d["items"])
    tot, odd_cls = ' class="tot"', ' class="odd"'
    fields = "".join(
        f'<p{tot if key == "total" else ""}>{esc(label)}<b class="f f{i}" data-l="{key}">{v}</b></p>'
        for i, (label, key, v) in enumerate(d["fields"], 1))
    after = "".join(f'<p{odd_cls if odd else ""}>{label}<b>{v}</b></p>' for label, v, odd in d["after"])
    record = "".join(
        f'<div style="--i:{i}" data-l="{key}"><dt>{B.t(d["names"][key], lang)}</dt><dd>{v}</dd></div>'
        for i, (_, key, v) in enumerate(d["fields"], 1))
    head = '</p><p class="c">'.join(B.t(x, lang) for x in d["receipt_head"])
    return f"""<section id="work" class="job doc" aria-labelledby="docflow"><div class="say"><h2 id="docflow">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p>
 <p>{B.t(d["say"], lang)}</p>{tech(p)}{links(B, p, lang, here)}{clip(B, "docflow", p, lang, here, d["clip"])}</div>
 <div class="bench" data-play><div class="receipt"><div class="rin"><p class="c">{head}</p><hr>
 {items}<hr>
 {fields}{after}</div><span class="scan"></span></div>
 <div class="slip"><h3>{B.t(d["record"], lang)}</h3><dl>{record}</dl><p class="sum">{B.t(d["sum"], lang)}</p><span class="hanko" lang="ja" aria-label="{esc(B.t(d["hanko"], lang))}">検査済</span></div>
 <p class="odd-note">{B.t(d["odd"], lang)}</p><button class="again" type="button">{B.t(d["again"], lang)}</button></div></section>
"""


def sba(B, lang, here):
    p, d = B.PROJECTS["sba"], D["sba"]
    rates = [v for _, v, _ in p["chart"]["rows"]]
    per100 = ", ".join(str(round(r)) for r in rates)
    a = round(rates[-1] / sum(rates) * 100)
    rows = "".join(f"<tr><td>{i}</td><td>{r:.2f}%</td></tr>" for i, r in enumerate(rates, 1))
    th1, th2 = (B.t(x, lang) for x in d["th"])
    label = B.t(d["label"], lang).replace("{out}", '<output id="n">1</output>')
    res = B.t(d["res"], lang)
    return f"""<section class="job sba" aria-labelledby="sba"><div class="say"><h2 id="sba">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p><p>{B.t(d["say"], lang)}</p>{tech(p)}{links(B, p, lang, here)}{clip(B, "sba", p, lang, here, d["clip"])}</div>
 <figure class="paper loans">{here_label(lang)}<canvas id="dots" data-rates="{",".join(f"{r:g}" for r in rates)}" data-tell="{esc(B.t(d["tell"], lang))}" role="img" aria-label="{esc(B.t(d["aria"], lang).replace("{list}", per100))}"></canvas>
 <p id="tell" aria-live="polite">{B.t(d["tell0"], lang)}</p><details class="tbl"><summary>{B.t(d["table"], lang)}</summary><table><tr><th>{th1}</th><th>{th2}</th></tr>{rows}</table></details><label for="cut">{label}</label><input id="cut" data-res="{esc(res)}" type="range" min="0" max="9" value="1"><p class="big" id="res">{res.replace("{a}", str(a)).replace("{n}", "10")}</p>
 <figcaption>{B.t(d["cap"], lang)}</figcaption></figure></section>
"""


def jlpt(B, lang, here):
    p, d = B.PROJECTS["jlpt"], D["jlpt"]
    kanji = "".join(
        f'<g class="kj" data-k="{ch}"{"" if j == 0 else " hidden"}>'
        + "".join(f'<path pathLength="1" style="--i:{i}" d="{s}"/>' for i, s in enumerate(strokes)) + "</g>"
        for j, (ch, strokes) in enumerate(KANJI.items()))
    return f"""<section class="job jl" aria-labelledby="jlpt"><div class="say"><h2 id="jlpt">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p><p>{B.t(d["say"], lang)}</p>{tech(p)}{links(B, p, lang, here)}{clip(B, "jlpt", p, lang, here, d["clip"])}</div>
 <div class="paper genko" data-play>{here_label(lang)}<div class="sq"><svg viewBox="0 0 109 109" role="img" aria-label="{esc(B.t(d["aria"], lang))}"><path class="guide" d="M54.5,0V109M0,54.5H109"/>{kanji}</svg><canvas id="trace" aria-hidden="true"></canvas></div><div class="tools"><button type="button" class="again">{B.t(d["draw"], lang)}</button><button type="button" id="nextk">{B.t(d["next"], lang)}</button><button type="button" id="wipe">{B.t(d["wipe"], lang)}</button></div><p class="tip2">{B.t(d["pen"], lang)}</p></div></section>
"""


def game(B, lang):
    """The RPG has no public code, demo or case page yet, so this section has no link row; the map is a sample."""
    d = D["game"]
    techs = "".join(f"<li>{stroke_icon(GAME_ICONS[k])}{B.t(label, lang)}</li>" for k, label in d["tech"])
    data = " ".join(f'data-{k}="{esc(B.t(d[k], lang))}"' for k in ("go", "win", "no"))
    return f"""<section class="job game" aria-labelledby="game"><div class="say"><h2 id="game">{B.t(d["title"], lang)}</h2><p class="big">{B.t(d["big"], lang)}</p><p>{B.t(d["say"], lang)}</p><ul class="tech">{techs}</ul></div>
 <figure class="paper world">{here_label(lang, d["here"])}<canvas id="world" tabindex="0" role="img" aria-label="{esc(B.t(d["aria"], lang))}"></canvas><p id="score" aria-live="polite" {data}>{B.t(d["start"], lang)}</p><div class="tools"><button type="button" id="newmap">{B.t(d["new"], lang)}</button></div><figcaption>{B.t(d["cap"], lang)}</figcaption></figure></section>
"""


def runescan(B, lang, here):
    p, d = B.PROJECTS["runescan"], D["runescan"]
    return f"""<section class="job rune" aria-labelledby="runescan"><div class="say"><h2 id="runescan">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p><p>{B.t(d["say"], lang)}</p>{tech(p)}{links(B, p, lang, here)}</div>
 <div class="paper plot">{B.figure(p["chart"], lang, compact=True, rows=B.MINI["runescan"], table=False)}</div></section>
"""


def pair(B, lang, here):
    r, m = B.PROJECTS["rti"], B.PROJECTS["memoforge"]
    d, dm = D["rti"], D["memoforge"]
    low, high, total = d["counts"]
    rnd = random.Random(7)
    env = "".join(
        f'<i style="--i:{i};--r:{rnd.randint(-9, 9)}deg" class="{"a " if i < low else ""}{"b" if i < high else ""}"></i>'
        for i in range(total))
    ta, tb = B.t(d["a"], lang), B.t(d["b"], lang)
    return f"""<section class="pair"><div class="job2" aria-labelledby="rti"><h2 id="rti">{r["name"]}</h2><p>{B.t(d["say"], lang)}</p><div class="env first" id="env" aria-hidden="true">{env}</div><p class="tray" id="tray" data-a="{esc(ta)}" data-b="{esc(tb)}">{ta}</p><p class="go piece"><button type="button" class="key" id="deliver" data-a="{esc(B.t(d["to_b"], lang))}" data-b="{esc(B.t(d["to_a"], lang))}">{B.t(d["to_b"], lang)}</button></p>{tech(r)}{links(B, r, lang, here)}</div>
 <div class="job2" aria-labelledby="memoforge"><h2 id="memoforge">{m["name"]}</h2><p>{B.t(dm["say"], lang)}</p><div class="paper plot">{B.figure(m["chart"], lang, compact=True, rows=B.MINI["memoforge"], table=False)}</div>{tech(m)}{links(B, m, lang, here)}</div></section>
"""


def with_me(B, lang):
    d = D["with"]
    traits = "".join(f"<div><h3>{B.t(h, lang)}</h3><p>{B.t(x, lang).replace('{tests}', str(B.tests_total()))}</p></div>"
                     for h, x in d["traits"])
    return (f'<section class="with" id="about" aria-labelledby="about-title"><h2 id="about-title">{B.t(d["title"], lang)}</h2>'
            f'<div class="traits">{traits}</div><p class="with-note">{B.t(d["note"], lang)}</p></section>\n')


def home(lang, B):
    page = ""
    here = B.out_path(lang, page)
    top, _ = B.head(lang, page, B.t(C.META["title"], lang), B.t(C.META["description"], lang), B.person_ld())
    more = f'<section class="sec wrap" id="more" aria-label="{esc(B.t(C.SECTIONS["more"][0], lang))}">{B.more_work(lang)}</section>\n'
    body = (B.topbar(lang, page) + '<main id="main">\n' + hero(B, lang, here) + nums(B, lang) + docflow(B, lang, here)
            + sba(B, lang, here) + jlpt(B, lang, here) + game(B, lang) + runescan(B, lang, here) + pair(B, lang, here)
            + more + with_me(B, lang) + B.experience(lang, page) + B.skills(lang, page) + B.credentials(lang, page)
            + B.education(lang) + B.contact(lang) + "</main>\n")
    credits = f'<p class="credits">{B.t(D["credits"], lang)}</p>'
    foot = B.footer(lang, page).replace("  </div>\n</footer>", f"    {credits}\n  </div>\n</footer>", 1)
    return top + body + foot
