"""The home page. Each featured project gets one piece you can use: a receipt being checked, the loan risk dots, kanji
stroke order, and the router's results. Numbers come from content.py; the look is in assets/desk.css and desk.js.

build.py calls home(lang, B), where B is the build module, so the page shares its helpers (head, topbar, the section
builders) instead of copying them.
"""

import html
import json
import random
from pathlib import Path

import content as C

KANJI = json.loads((Path(__file__).resolve().parent / "kanji.json").read_text(encoding="utf-8"))["strokes"]
D = C.DESK


def esc(s):
    return html.escape(s, quote=True)


def go(B, p, lang, here, label=None):
    """The two links under a project: the main one (case study or live demo) and the code."""
    first = B.t(label, lang) if label else B.t(D["case"], lang)
    href = p["demo"] if label else B.rel(here, B.out_path(lang, f"work/{p['slug']}/"))
    case = "" if not label else f'<a href="{B.rel(here, B.out_path(lang, "work/" + p["slug"] + "/"))}">{B.t(D["case"], lang)}</a>'
    return (f'<p class="go"><a class="key" href="{href}">{first}</a>{case}'
            f'<a href="{p["code"]}">{B.t(D["code"], lang)}</a></p>')


def clip(B, name, p, lang, here, caption):
    alt = f"{p['name']}: {B.t(caption, lang).rstrip('.。')}"
    return (f'<figure class="print" data-play="{esc(B.t(D["play"], lang))}" data-pause="{esc(B.t(D["pause"], lang))}">'
            f'<video muted loop playsinline preload="none" width="1120" height="700" '
            f'poster="{B.rel(here, f"assets/clips/{name}-poster.webp")}" src="{B.rel(here, f"assets/clips/{name}.mp4")}" '
            f'aria-label="{esc(alt)}"></video><figcaption>{B.t(caption, lang)}</figcaption></figure>')


def hero(B, lang, here):
    cv = B.rel(here, "assets/cv/" + C.CVS[0]["file"])
    photo = B.img("arnav", B.t(C.NAME, lang), here, "", "(max-width: 700px) 60vw, 270px", eager=True)
    yomi = '<p class="yomi">アルナブ・シンハ</p>' if lang == "ja" else ""
    return f"""<section class="hero"><h1 lang="en">Arnav Sinha</h1>
 <div class="paper card-note">{yomi}<p class="lede">{B.t(C.HERO["lede"], lang)}</p><p>{B.t(D["sub"], lang)}</p><p class="cta"><a class="key" href="#work">{B.t(D["cta_work"], lang)}</a><a href="{cv}">{B.t(D["cta_cv"], lang)}</a><a href="{C.GITHUB}">GitHub</a></p></div>
 <figure class="photo">{photo}</figure></section>
"""


def nums(B, lang):
    proof = {x["project"]: x for x in C.PROOF}
    tone = ["w", "y", "p", "w"]
    items = "".join(
        f'<li class="{tone[i]}"><b>{proof[slug]["value"]}</b>{B.t(label, lang)}'
        f'<span><a href="{proof[slug]["href"]}">{B.PROJECTS[slug]["name"]}</a></span></li>'
        for i, (slug, label) in enumerate(D["nums"]))
    note = B.t(C.PROOF_NOTE, lang).replace("{tests}", str(B.tests_total()))
    return f'<ul class="nums">{items}</ul>\n<p class="nums-note">{note}</p>\n'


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
    head = "</p><p class=\"c\">".join(B.t(x, lang) for x in d["receipt_head"])
    return f"""<section id="work" class="job doc" aria-labelledby="docflow-title"><div class="say"><h2 id="docflow-title">{p["name"]}</h2><p class="big">{B.t(p["tagline"], lang)}</p>
 <p>{B.t(d["say"], lang)}</p>{go(B, p, lang, here, C.UI["replay"])}{clip(B, "docflow", p, lang, here, d["clip"])}</div>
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
    return f"""<section class="job sba" aria-labelledby="sba-title"><div class="say"><h2 id="sba-title">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p>{go(B, p, lang, here, d["demo"])}{clip(B, "sba", p, lang, here, d["clip"])}</div>
 <figure class="paper loans"><canvas id="dots" data-rates="{",".join(f"{r:g}" for r in rates)}" data-tell="{esc(B.t(d["tell"], lang))}" role="img" aria-label="{esc(B.t(d["aria"], lang).replace("{list}", per100))}"></canvas>
 <p id="tell" aria-live="polite">{B.t(d["tell0"], lang)}</p><details class="tbl"><summary>{B.t(d["table"], lang)}</summary><table><tr><th>{th1}</th><th>{th2}</th></tr>{rows}</table></details><label for="cut">{label}</label><input id="cut" data-res="{esc(res)}" type="range" min="0" max="9" value="1"><p class="big" id="res">{res.replace("{a}", str(a)).replace("{n}", "10")}</p>
 <figcaption>{B.t(d["cap"], lang)}</figcaption></figure></section>
"""


def jlpt(B, lang, here):
    p, d = B.PROJECTS["jlpt"], D["jlpt"]
    kanji = "".join(
        f'<g class="kj" data-k="{ch}"{"" if j == 0 else " hidden"}>'
        + "".join(f'<path pathLength="1" style="--i:{i}" d="{s}"/>' for i, s in enumerate(strokes)) + "</g>"
        for j, (ch, strokes) in enumerate(KANJI.items()))
    return f"""<section class="job jl" aria-labelledby="jlpt-title"><div class="say"><h2 id="jlpt-title">{p["name"]}</h2><p class="big">{B.t(d["big"], lang)}</p><p>{B.t(d["say"], lang)}</p>{go(B, p, lang, here, d["demo"])}{clip(B, "jlpt", p, lang, here, d["clip"])}</div>
 <div class="paper genko" data-play><svg viewBox="0 0 109 109" role="img" aria-label="{esc(B.t(d["aria"], lang))}"><path class="guide" d="M54.5,0V109M0,54.5H109"/>{kanji}</svg><canvas id="trace" aria-hidden="true"></canvas><div class="tools"><button type="button" class="again">{B.t(d["draw"], lang)}</button><button type="button" id="nextk">{B.t(d["next"], lang)}</button><button type="button" id="wipe">{B.t(d["wipe"], lang)}</button></div><p class="tip2">{B.t(d["pen"], lang)}</p></div></section>
"""


def runescan(B, lang, here):
    p, d = B.PROJECTS["runescan"], D["runescan"]
    return f"""<section class="job rune" aria-labelledby="runescan-title"><div class="say"><h2 id="runescan-title">{p["name"]}</h2><p class="big">{B.t(p["tagline"], lang)}</p><p>{B.t(d["say"], lang)}</p>{go(B, p, lang, here)}</div>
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
    return f"""<section class="pair"><div class="job2" aria-labelledby="rti-title"><h2 id="rti-title">{r["name"]}</h2><p>{B.t(d["say"], lang)}</p><div class="env first" id="env" aria-hidden="true">{env}</div><p class="tray" id="tray" data-a="{esc(ta)}" data-b="{esc(tb)}">{ta}</p><p class="go"><button type="button" class="key" id="deliver" data-a="{esc(B.t(d["to_b"], lang))}" data-b="{esc(B.t(d["to_a"], lang))}">{B.t(d["to_b"], lang)}</button><a href="{B.rel(here, B.out_path(lang, "work/rti/"))}">{B.t(D["case"], lang)}</a><a href="{r["code"]}">{B.t(D["code"], lang)}</a></p></div>
 <div class="job2" aria-labelledby="memoforge-title"><h2 id="memoforge-title">{m["name"]}</h2><p>{B.t(dm["say"], lang)}</p><div class="paper plot">{B.figure(m["chart"], lang, compact=True, rows=B.MINI["memoforge"], table=False)}</div>{go(B, m, lang, here)}</div></section>
"""


def home(lang, B):
    page = ""
    here = B.out_path(lang, page)
    top, _ = B.head(lang, page, B.t(C.META["title"], lang), B.t(C.META["description"], lang), B.person_ld())
    more = f'<section class="sec wrap" id="more" aria-label="{esc(B.t(C.SECTIONS["more"][0], lang))}">{B.more_work(lang)}</section>\n'
    body = (B.topbar(lang, page) + '<main id="main">\n' + hero(B, lang, here) + nums(B, lang) + docflow(B, lang, here)
            + sba(B, lang, here) + jlpt(B, lang, here) + runescan(B, lang, here) + pair(B, lang, here) + more
            + B.about(lang) + B.experience(lang, page) + B.skills(lang, page) + B.credentials(lang, page)
            + B.education(lang) + B.contact(lang) + "</main>\n")
    credits = f'<p class="credits">{B.t(D["credits"], lang)}</p>'
    foot = B.footer(lang, page).replace("  </div>\n</footer>", f"    {credits}\n  </div>\n</footer>", 1)
    return top + body + foot
