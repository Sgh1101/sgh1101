"""data/projects.json을 읽어 index.html과 p/<slug>.html을 만든다. 실행: python3 build.py"""
import json, html, os, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, "data", "projects.json"), encoding="utf-8"))
P, PS = D["profile"], D["projects"]
e = html.escape
ORDER = ["사용 중", "거의 완성", "개발 중", "완성", "쉬는 중", "중단"]
STC = {"사용 중": "green", "거의 완성": "teal", "개발 중": "blue", "완성": "indigo", "쉬는 중": "orange", "중단": "gray"}
FONT = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'


def safe(u):
    return u if u.startswith("https://") else ""


def head(title, desc, css):
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
{FONT}<link rel="stylesheet" href="{css}"></head><body>"""


def nav(prefix):
    gh = P["links"][0]["url"]
    return f"""<nav><div class="wrap"><a class="brand" href="{prefix}/">{e(P["name"])}</a>
<a href="{prefix}/#work">작품</a><a href="{prefix}/#skills">기술</a><a href="{gh}" rel="noopener">GitHub</a></div></nav>"""


def icon(p, cls="ic"):
    a, b = p["color"]
    return f'<span class="{cls}" style="--a:{a};--b:{b}">{e(p.get("mark") or p["name"][0].upper())}</span>'


def pill(s):
    return f'<span class="pill {STC.get(s, "gray")}">{e(s)}</span>'


def card(p):
    a, b = p["color"]
    return f"""<a class="card" href="/p/{p["slug"]}">{icon(p)}<div class="cb"><h3>{e(p["name"])}</h3><p>{e(p["tagline"])}</p>
<div class="meta">{pill(p["status"])}<span>{e(p["cat"])}</span></div></div></a>"""


def hero_tile(p):
    a, b = p["color"]
    return f"""<a class="tile" href="/p/{p["slug"]}" style="--a:{a};--b:{b}"><div class="tt">{pill(p["status"])}
<h3>{e(p["name"])}<small>{e(p["en"])}</small></h3><p>{e(p["tagline"])}</p><span class="more">자세히 보기 ›</span></div>{icon(p, "big")}</a>"""


def index():
    feat = [p for p in PS if p.get("featured")]
    rest = [p for p in PS if not p.get("featured")]
    rest.sort(key=lambda p: (ORDER.index(p["status"]) if p["status"] in ORDER else 9, p["date"]), reverse=False)
    cats = sorted({p["cat"] for p in PS})
    count = {s: sum(p["status"] == s for p in PS) for s in ORDER}
    stats = "".join(f'<li><b>{n}</b><span>{e(s)}</span></li>' for s, n in count.items() if n)
    out = head(f'{P["name"]} · 만든 것들', P["headline"], "/style.css") + nav("")
    out += f"""<header class="hero"><div class="wrap">
<p class="hi">안녕하세요, {e(P["name"])}예요.</p><h1>{e(P["headline"])}</h1><p class="lead">{e(P["intro"])}</p>
<ul class="stats"><li><b>{len(PS)}</b><span>소개하는 작품</span></li>{stats}</ul></div></header>
<main class="wrap"><section id="work"><h2>대표작</h2><div class="tiles">{"".join(hero_tile(p) for p in feat)}</div></section>
<section><h2>더 만든 것들</h2><div class="filters" role="group" aria-label="분류">
<button type="button" aria-pressed="true" data-c="">전체</button>{"".join(f'<button type="button" aria-pressed="false" data-c="{e(c)}">{e(c)}</button>' for c in cats)}</div>
<div class="grid" id="grid">{"".join(card(p).replace('<a class="card"', f'<a class="card" data-c="{e(p["cat"])}"', 1) for p in rest)}</div></section>
<section id="skills"><h2>주로 쓰는 기술</h2><ul class="skills">{"".join(f"<li>{e(s)}</li>" for s in P["skills"])}</ul></section></main>
<footer><div class="wrap">{e(P["name"])} · <a href="{P["links"][0]["url"]}" rel="noopener">GitHub</a></div></footer>
<script>{{const g=document.getElementById('grid');document.querySelector('.filters').addEventListener('click',ev=>{{const b=ev.target.closest('button');if(!b)return;
document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));
g.querySelectorAll('.card').forEach(c=>c.hidden=!!b.dataset.c&&c.dataset.c!==b.dataset.c)}})}}</script></body></html>"""
    return out


def li(xs):
    return "".join(f"<li>{e(x)}</li>" for x in xs)


def detail(i, p):
    a, b = p["color"]
    prev, nxt = PS[i - 1], PS[(i + 1) % len(PS)]
    links = "".join(f'<a class="btn{" pri" if k == 0 else ""}" href="{e(u)}" rel="noopener">{t}</a>'
                    for k, (t, u) in enumerate([(f"사이트 열기 ↗", safe(p["site"])), ("GitHub 보기 ↗", safe(p["repo"]))]) if u)
    todo = f'<ul class="todo">{li(p["todo"])}</ul>' if p["todo"] else '<p class="none">정해진 남은 일이 없어요.</p>'
    d = p["date"].replace("-", ".")
    out = head(f'{p["name"]} · {P["name"]}', p["tagline"], "/style.css") + nav("")
    out += f"""<header class="phero" style="--a:{a};--b:{b}"><div class="wrap"><a class="back" href="/#work">‹ 모든 작품</a>
<div class="ph">{icon(p, "big")}<div><p class="cat">{e(p["cat"])} · {e(p["en"])}</p><h1>{e(p["name"])}</h1><p class="lead">{e(p["tagline"])}</p>
<div class="links">{links}</div></div></div></div></header>
<main class="wrap detail"><section class="now"><h2>현황</h2><dl><div><dt>상태</dt><dd>{pill(p["status"])}</dd></div>
<div><dt>마지막 작업</dt><dd>{d}</dd></div><div><dt>분류</dt><dd>{e(p["cat"])}</dd></div></dl>
<div class="cols"><div><h3>된 것</h3><ul class="done">{li(p["done"])}</ul></div><div><h3>남은 것</h3>{todo}</div></div></section>
<section><h2>소개</h2><p class="body">{e(p["about"])}</p></section>
<section><h2>주요 기능</h2><ul class="feats">{li(p["features"])}</ul></section>
<section><h2>어떻게 돌아가나요</h2><p class="body">{e(p["how"])}</p></section>
<section><h2>사용한 기술</h2><ul class="skills">{li(p["tags"])}</ul></section>
<nav class="pn"><a href="/p/{prev["slug"]}"><small>이전</small>{e(prev["name"])}</a><a href="/p/{nxt["slug"]}"><small>다음</small>{e(nxt["name"])}</a></nav></main>
<footer><div class="wrap">{e(P["name"])} · <a href="/">모든 작품</a></div></footer></body></html>"""
    return out


open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(index())
pd = os.path.join(ROOT, "p")
shutil.rmtree(pd, ignore_errors=True)
os.makedirs(pd)
for i, p in enumerate(PS):
    open(os.path.join(pd, p["slug"] + ".html"), "w", encoding="utf-8").write(detail(i, p))
print("built", len(PS), "projects")
