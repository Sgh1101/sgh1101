"""data/projects.json을 읽어 index.html과 p/<slug>.html을 만든다. 실행: python3 build.py"""
import json, html, os, shutil, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, "data", "projects.json"), encoding="utf-8"))
P, PS = D["profile"], D["projects"]
GH = P["links"][0]["url"]


def e(s):
    """HTML로 안전하게 바꾸고, 가운뎃점이 줄 맨 앞에 오지 않게 앞 칸을 붙인다."""
    return html.escape(s).replace(" · ", "\u00a0· ")


ORDER = ["사용 중", "거의 완성", "개발 중", "완성", "쉬는 중", "중단"]
FONT = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'

# 작품 아이콘(24x24). class="b"는 뒤에 깔리는 반투명 층, class="l"은 선으로 그리는 층.
ICONS = {
    "mano": '<rect class="b" x="4" y="2" width="11" height="20" rx="2.8"/><circle class="b" cx="15" cy="14" r="6"/><circle cx="15" cy="14" r="3"/>',
    "13": '<circle class="b" cx="12" cy="12" r="8.5"/><path class="l" d="M12 2v6M12 16v6M2 12h6M16 12h6"/><circle cx="12" cy="12" r="1.6"/>',
    "atrium": '<path class="b" d="M3 21V11a9 9 0 0 1 18 0v10z"/><path class="b" d="M6.5 21v-9.5a5.500 5.500 0 0 1 11 0V21z"/><path d="M10 21v-8.500a2 2 0 0 1 4 0V21z"/>',
    "chattttt": '<path class="b" d="M6 3h9a4 4 0 0 1 4 4v3a4 4 0 0 1-4 4H8l-4 3v-4.500A4 4 0 0 1 2 10V7a4 4 0 0 1 4-4z"/><path d="M12 9h6a4 4 0 0 1 4 4v1.500a4 4 0 0 1-2 3.400V21l-3.500-2.500H12a4 4 0 0 1-4-4V13a4 4 0 0 1 4-4z"/>',
    "donghae-mc": '<path d="M12 2l9 5-9 5-9-5z"/><path class="b" d="M3 8.500l8.300 4.600V22L3 17.300z"/><path class="b" d="M21 8.500l-8.300 4.600V22l8.300-4.700z"/>',
    "jamkkan": '<circle class="b" cx="12" cy="12" r="10"/><path d="M8.300 6.500l1.900-.5 1.500 3.300-1.400 1.300a8 8 0 0 0 3.200 3.200l1.300-1.400 3.300 1.500-.5 1.900c-.2.800-.9 1.300-1.700 1.200A9.600 9.600 0 0 1 7.100 8.200c-.1-.8.400-1.500 1.200-1.700z"/>',
    "finger-remote": '<rect class="b" x="5" y="2" width="14" height="20" rx="3.500"/><path class="l" d="M8.500 9L12 5.500 15.500 9M8.500 15l3.500 3.500 3.500-3.500"/>',
    "wifi-scan": '<path class="l b2" d="M2.500 9.500a13.500 13.500 0 0 1 19 0"/><path class="l" d="M6.300 13.300a8 8 0 0 1 11.400 0"/><circle cx="12" cy="18" r="2"/>',
    "alram-mail": '<rect class="b" x="2" y="6" width="18" height="14" rx="3"/><path class="l" d="M5 10.500l6 4.300 6-4.300"/><circle cx="19" cy="6.500" r="3.500"/>',
    "insta-save": '<rect class="b" x="3" y="3" width="18" height="18" rx="5"/><path class="l" d="M12 7v8M8.500 11.800L12 15.300l3.500-3.500"/>',
    "x-downloader": '<circle class="b" cx="12" cy="10" r="8"/><path d="M10 6.500l5.500 3.500-5.500 3.500z"/><path class="l" d="M6 21.500h12"/>',
    "agentnest": '<path class="l b2" d="M12 6L5.500 17h13z"/><circle cx="12" cy="6" r="3.400"/><circle cx="5.500" cy="17" r="3.400"/><circle cx="18.500" cy="17" r="3.400"/>',
    "watch-wordbook": '<path class="b" d="M8 1.500h8l1 5H7zM7 17.500h10l-1 5H8z"/><circle class="b" cx="12" cy="12" r="7.500"/><path class="l" d="M9 15.200l3-7 3 7M10.100 13h3.800"/>',
    "brawl-arena": '<circle class="b" cx="12" cy="12" r="10"/><path class="l" d="M12 4.500v1M12 18.500v1M4.500 12h1M18.500 12h1"/><circle cx="12" cy="12" r="4.200"/>',
}


def safe(u):
    return u if u.startswith("https://") else ""


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#161617">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
{FONT}<link rel="stylesheet" href="/style.css"></head><body>
<nav class="bar" aria-label="사이트"><div class="wrap"><a class="brand" href="/">{e(P["name"])}</a>
<a href="/#work">대표작</a><a href="/#more">더 보기</a><a href="/#skills">기술</a></div></nav>"""


FOOT = f"""<footer><div class="wrap"><span>{e(P["name"])}</span><a href="/">모든 작품</a><a href="{GH}" rel="noopener">GitHub</a></div></footer>"""


def icon(p):
    a, b = p["color"]
    glyph = ICONS.get(p["slug"])
    inner = f'<svg viewBox="0 0 24 24">{glyph}</svg>' if glyph else e(p.get("mark") or p["name"][0].upper())
    return f'<span class="ic" style="--a:{a};--b:{b}" aria-hidden="true">{inner}</span>'


def webp_size(path):
    """webp 파일 머리에서 가로·세로를 읽는다(그림이 늦게 떠도 화면이 밀리지 않게)."""
    d = open(path, "rb").read(30)
    if d[12:16] == b"VP8 ":
        w, h = struct.unpack("<HH", d[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if d[12:16] == b"VP8L":
        n = struct.unpack("<I", d[21:25])[0]
        return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    return int.from_bytes(d[24:27], "little") + 1, int.from_bytes(d[27:30], "little") + 1


def shot(p, lazy=True):
    w, h = webp_size(os.path.join(ROOT, "img", p["slug"] + ".webp"))
    return f'<img src="/img/{p["slug"]}.webp" width="{w}" height="{h}" alt="{e(p["img"])}"{" loading=lazy" if lazy else ""}>'


def card(p, cls=""):
    top = f'<div class="shot">{shot(p)}</div>' if p.get("img") else icon(p)
    cls = " ".join(filter(None, ["card", "pic" if p.get("img") else "", cls]))
    return f"""<a class="{cls}" data-c="{e(p["cat"])}" href="/p/{p["slug"]}">{top}<div class="tx"><h3>{e(p["name"])}</h3><p>{e(p["tagline"])}</p>
<span class="st">{e(p["cat"])} · {e(p["status"])}</span><span class="go">자세히 보기</span></div></a>"""


# 첫 화면의 유리 도형. 작품에서 가져온 조작 요소들: 토글, 슬라이더, 조준점, 워치, 말풍선.
STAGE = """<div class="stage" aria-hidden="true">
<svg class="guide" viewBox="0 0 1400 560"><path d="M150 210h330M315 90v240M560 300h280M700 160v280M880 150h420M1125 40v220M60 430h460M1010 400h300M1160 290v230"/>
<circle cx="315" cy="210" r="112"/><circle cx="255" cy="210" r="52"/><circle cx="375" cy="210" r="52"/><circle cx="700" cy="300" r="122"/><circle cx="1160" cy="410" r="150"/><circle cx="1160" cy="410" r="84"/><circle cx="1215" cy="150" r="86"/></svg>
<i class="fill tg"></i><i class="glass tgl"></i>
<i class="fill track"></i><i class="fill blue"></i><i class="glass lens"></i>
<i class="glass aim"><svg viewBox="0 0 100 100"><path d="M50 14v24M50 62v24M14 50h24M62 50h24"/></svg></i>
<i class="fill spec"></i><i class="glass bub"></i><i class="glass orb"></i>
<i class="glass watch"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="74"/><path d="M100 100V52M100 100l32 20"/></svg></i>
<i class="glass edge"></i></div>"""


def index():
    feat = [p for p in PS if p.get("featured")]
    rest = [p for p in PS if not p.get("featured")]
    rest.sort(key=lambda p: p["date"], reverse=True)
    rest.sort(key=lambda p: (not p.get("img"), ORDER.index(p["status"]) if p["status"] in ORDER else 9))
    cats = sorted({p["cat"] for p in rest})
    btn = lambda c, t, on: f'<button type="button" aria-pressed="{"true" if on else "false"}" data-c="{e(c)}">{e(t)}</button>'
    return head(f'{P["name"]} · 만든 것들', P["headline"]) + f"""
<header class="hero">{STAGE}<div class="wrap"><h1>{e(P["headline"])}</h1></div></header>
<main><section class="band intro"><div class="wrap"><p>{e(P["intro"])}</p></div></section>
<section class="band" id="work"><div class="wrap"><h2 class="vh">대표작</h2><div class="cards">{"".join(card(p, "wide" if i == 0 else "") for i, p in enumerate(feat))}</div></div></section>
<section class="band alt" id="more"><div class="wrap"><h2>더 만든 것들</h2><p class="sub">대표작 말고도 {len(rest)}개가 더 있어요. 분류별로 골라 볼 수 있어요.</p>
<div class="filters" role="group" aria-label="분류">{btn("", "전체", True)}{"".join(btn(c, c, False) for c in cats)}</div>
<div class="cards" id="grid">{"".join(card(p) for p in rest)}</div></div></section>
<section class="band" id="skills"><div class="wrap"><h2>주로 쓰는 기술</h2><ul class="skills">{li(P["skills"])}</ul>
<a class="go big" href="{GH}" rel="noopener">GitHub에서 코드 보기</a></div></section></main>
{FOOT}
<script>{{const f=document.querySelector('.filters');f.addEventListener('click',ev=>{{const b=ev.target.closest('button');if(!b)return;
f.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('#grid .card').forEach(c=>c.hidden=!!b.dataset.c&&c.dataset.c!==b.dataset.c)}})}}</script></body></html>
"""


def li(xs):
    return "".join(f"<li>{e(x)}</li>" for x in xs)


def detail(i, p):
    a, b = p["color"]
    prev, nxt = PS[i - 1], PS[(i + 1) % len(PS)]
    links = "".join(f'<a class="btn{" pri" if k == 0 else ""}" href="{e(u)}" rel="noopener">{t}</a>'
                    for k, (t, u) in enumerate((t, u) for t, u in [("사이트 열기", safe(p["site"])), ("GitHub 보기", safe(p["repo"]))] if u))
    links = f'<div class="links">{links}</div>' if links else ""
    pic = f'<div class="wrap figure">{shot(p, False)}</div>' if p.get("img") else ""
    todo = f'<ul class="todo">{li(p["todo"])}</ul>' if p["todo"] else '<p class="none">정해진 남은 일이 없어요.</p>'
    return head(f'{p["name"]} · {P["name"]}', p["tagline"]) + f"""
<main><header class="phero{" haspic" if pic else ""}" style="--a:{a};--b:{b}"><div class="wrap">{icon(p)}<h1>{e(p["name"])}</h1><p class="en">{e(p["en"])}</p><p class="lead">{e(p["tagline"])}</p>{links}</div></header>{pic}
<section class="band"><div class="wrap read"><p class="about">{e(p["about"])}</p>
<dl class="facts"><div><dt>상태</dt><dd>{e(p["status"])}</dd></div><div><dt>마지막 작업</dt><dd>{p["date"].replace("-", ".")}</dd></div><div><dt>분류</dt><dd>{e(p["cat"])}</dd></div></dl></div></section>
<section class="band alt"><div class="wrap"><h2>주요 기능</h2><ul class="feats">{li(p["features"])}</ul></div></section>
<section class="band"><div class="wrap read"><h2>어떻게 돌아가나요</h2><p class="body">{e(p["how"])}</p><ul class="tags">{li(p["tags"])}</ul></div></section>
<section class="band alt"><div class="wrap"><h2>어디까지 왔나요</h2><div class="cols"><div><h3>된 것</h3><ul class="done">{li(p["done"])}</ul></div><div><h3>남은 것</h3>{todo}</div></div></div></section>
<nav class="pn wrap" aria-label="다른 작품"><a href="/p/{prev["slug"]}"><small>이전 작품</small>{e(prev["name"])}</a><a href="/p/{nxt["slug"]}"><small>다음 작품</small>{e(nxt["name"])}</a></nav></main>
{FOOT}</body></html>
"""


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


write(os.path.join(ROOT, "index.html"), index())
pd = os.path.join(ROOT, "p")
shutil.rmtree(pd, ignore_errors=True)
os.makedirs(pd, exist_ok=True)
for i, p in enumerate(PS):
    write(os.path.join(pd, p["slug"] + ".html"), detail(i, p))
print("built", len(PS), "projects")
