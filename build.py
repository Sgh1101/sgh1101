"""data/projects.json을 읽어 index.html과 p/<slug>.html을 만든다. 실행: python3 build.py"""
import json, html, os, shutil, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, "data", "projects.json"), encoding="utf-8"))
P, PS = D["profile"], D["projects"]
GH = P["links"][0]["url"]
EMAIL_LINK = next((x for x in P["links"] if x["url"].startswith("mailto:")), None)
EMAIL_ADDR = EMAIL_LINK["url"].removeprefix("mailto:") if EMAIL_LINK else ""
SITE = "https://sgh1101.vercel.app"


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
    "gh-mc": '<path d="M12 2l9 5-9 5-9-5z"/><path class="b" d="M3 8.500l8.300 4.600V22L3 17.300z"/><path class="b" d="M21 8.500l-8.300 4.600V22l8.300-4.700z"/>',
    "talchul": '<path class="l" d="M14.500 9.500L20 4M15.500 4H20V8.500"/><path d="M8.300 6.500l1.900-.5 1.500 3.300-1.400 1.300a8 8 0 0 0 3.200 3.200l1.300-1.400 3.300 1.500-.5 1.900c-.2.800-.9 1.300-1.700 1.200A9.600 9.600 0 0 1 7.100 8.200c-.1-.8.400-1.500 1.200-1.700z"/>',
    "finger-remote": '<rect class="b" x="5" y="2" width="14" height="20" rx="3.500"/><path class="l" d="M8.500 9L12 5.500 15.500 9M8.500 15l3.500 3.500 3.500-3.500"/>',
    "wifi-scan": '<path class="l b2" d="M2.500 9.500a13.500 13.500 0 0 1 19 0"/><path class="l" d="M6.300 13.300a8 8 0 0 1 11.400 0"/><circle cx="12" cy="18" r="2"/>',
    "alram-mail": '<rect class="b" x="2" y="6" width="18" height="14" rx="3"/><path class="l" d="M5 10.500l6 4.300 6-4.300"/><circle cx="19" cy="6.500" r="3.500"/>',
    "insta-save": '<rect class="b" x="3" y="3" width="18" height="18" rx="5"/><path class="l" d="M12 7v8M8.500 11.800L12 15.300l3.500-3.500"/>',
    "x-downloader": '<circle class="b" cx="12" cy="10" r="8"/><path d="M10 6.500l5.500 3.500-5.500 3.500z"/><path class="l" d="M6 21.500h12"/>',
    "snapcam": '<rect class="b" x="2.5" y="5.5" width="13.5" height="13" rx="3"/><path class="b" d="M16 10l5.5-3v10L16 14z"/><circle cx="9.25" cy="12" r="2.6"/>',
    "yt-studio": '<rect class="b" x="2.5" y="4" width="19" height="14" rx="4"/><path d="M10 8.2L15.5 11L10 13.8z"/><path class="l" d="M7 21h10"/>',
    "swift-finder": '<path class="b" d="M2.500 7a2.500 2.500 0 0 1 2.500-2.500h4l2 2.500h8A2.500 2.500 0 0 1 21.500 9.500V17a2.500 2.500 0 0 1-2.500 2.500H5A2.500 2.500 0 0 1 2.500 17z"/><path d="M13 9l-4.500 5h3l-1 4 4.500-5h-3z"/>',
    "airzip": '<rect class="b" x="4" y="2.500" width="16" height="19" rx="3.500"/><path class="l" d="M12 3v2M12 7v2M12 11v2"/><rect x="10" y="14" width="4" height="5" rx="1.300"/>',
    "valopulse": '<path class="b" d="M12 2l9 5v10l-9 5-9-5V7z"/><path class="l" d="M4.500 12h4l2-4.500 3 9 2-4.500h4"/>',
    "phone-agent": '<rect class="b" x="7" y="2.500" width="10" height="19" rx="2.800"/><path class="l" d="M12 8.500v7M9.500 10.500v3M14.500 10.500v3M3.500 10v4M20.500 10v4"/>',
    "gallery": '<rect class="b" x="5" y="2" width="14" height="20" rx="3.500"/><path d="M10 8.500l5 3.500-5 3.500z"/>',
    "agentnest": '<path class="l b2" d="M12 6L5.500 17h13z"/><circle cx="12" cy="6" r="3.400"/><circle cx="5.500" cy="17" r="3.400"/><circle cx="18.500" cy="17" r="3.400"/>',
}


def safe(u):
    return u if u.startswith("https://") else ""


def head(title, desc, path="/", og_img="/img/og.png"):
    url = SITE + path
    img_url = SITE + og_img
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#f4f2ed" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#121211" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website"><meta property="og:url" content="{e(url)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{e(img_url)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(img_url)}">
{FONT}<link rel="stylesheet" href="/style.css"></head><body>
<nav class="bar" aria-label="사이트"><div class="wrap"><a class="brand" href="/"><b aria-hidden="true"></b>{e(P["name"])}</a>
<a href="/#about">소개</a><a href="/#work">메인 작업</a><a href="/#more">더 보기</a><a href="/#skills">기술</a></div></nav>"""


FOOT_EMAIL = f'<a href="mailto:{e(EMAIL_ADDR)}">{e(EMAIL_ADDR)}</a>' if EMAIL_ADDR else ""
FOOT = f"""<footer><div class="wrap"><span>{e(P["name"])}</span><a href="/">모든 작품</a><a href="{GH}" rel="noopener">GitHub</a>{FOOT_EMAIL}</div></footer>"""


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
    top = f'<a class="shot" href="/p/{p["slug"]}" tabindex="-1" aria-hidden="true">{shot(p)}</a>' if p.get("img") else ""
    cls = " ".join(filter(None, ["card", "pic" if p.get("img") else "", cls]))
    dls = [(t, safe(u)) for t, u in p.get("downloads", []) if safe(u)]
    dl_html = ""
    if dls:
        btns = "".join(
            f'<a class="dl-btn" href="{e(u)}" download rel="noopener">↓ {e(t)}</a>'
            for t, u in dls
        )
        dl_html = f'<div class="dl-row">{btns}</div>'
    return f"""<article class="{cls}" data-c="{e(p["cat"])}">{top}<div class="tx"><a class="card-main" href="/p/{p["slug"]}"><div class="row">{icon(p)}<span class="st">{e(p["cat"])}<i></i>{e(p["status"])}</span></div><h3>{e(p["name"])}</h3><p>{e(p["tagline"])}</p></a>{dl_html}<a class="go" href="/p/{p["slug"]}">자세히 보기</a></div></article>"""


def label(n, t):
    return f'<p class="lab"><span>{n}</span>{t}</p>'


def about():
    a = P["about"]
    pts = "".join(f"<li><b>{e(t)}</b>{e(x)}</li>" for t, x in a["points"])
    return f'''<section class="band alt" id="about"><div class="wrap">{label("01", "소개")}<div class="me"><div><h2>{e(a["title"])}</h2>{paras(a["text"])}</div><ul class="pts">{pts}</ul></div></div></section>'''


def views(page):
    """조회수 표시. 숫자를 받기 전이나 저장소가 없으면 숨겨 둔다. 같은 탭에서는 페이지마다 한 번만 센다."""
    return f'''<p class="views" id="views" hidden>조회 <b></b>회</p><script>{{const el=document.getElementById('views'),k='seen:{page}';let v=true;try{{v=!sessionStorage.getItem(k)}}catch{{}}
fetch('/api/views',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{page:'{page}',visit:v}})}}).then(r=>r.ok?r.json():0).then(d=>{{if(!d)return;
try{{sessionStorage.setItem(k,1)}}catch{{}}el.querySelector('b').textContent=d.views.toLocaleString('ko-KR');el.hidden=false}}).catch(()=>{{}})}}</script>'''


def index():
    feat = [p for p in PS if p.get("featured")]
    rest = [p for p in PS if not p.get("featured")]
    rest.sort(key=lambda p: p["date"], reverse=True)
    rest.sort(key=lambda p: (not p.get("img"), ORDER.index(p["status"]) if p["status"] in ORDER else 9))
    cats = sorted({p["cat"] for p in rest})
    btn = lambda c, t, on: f'<button type="button" aria-pressed="{"true" if on else "false"}" data-c="{e(c)}">{e(t)}</button>'
    hero_email = f'<a class="btn" href="mailto:{e(EMAIL_ADDR)}">{e(EMAIL_LINK["label"])}</a>' if EMAIL_ADDR else ""
    return head(f'{P["name"]} · 만든 것들', P["intro"], "/", "/img/og.png") + f"""
<header class="hero"><div class="wrap"><div class="htx"><p class="now"><i></i>지금 만드는 중 · {e(feat[0]["name"])}</p>{views("home")}<h1>{e(P["headline"])}</h1><p class="intro">{e(P["intro"])}</p>
<div class="links"><a class="btn pri" href="#work">메인 작업 보기</a><a class="btn" href="{GH}" rel="noopener">GitHub</a>{hero_email}</div></div>
<div class="desk" aria-hidden="true">{"".join(f'<span class="sh s{i}">{shot(p, False)}</span>' for i, p in enumerate(f for f in feat if f.get("img")))}</div></div></header>
<main>{about()}<section class="band" id="work"><div class="wrap">{label("02", "메인 작업")}<h2>지금 가장 공들이는 세 가지</h2><div class="cards">{"".join(card(p, "wide" if i == 0 else "half") for i, p in enumerate(feat))}</div></div></section>
<section class="band alt" id="more"><div class="wrap">{label("03", "더 만든 것들")}<h2>그 밖에 {len(rest)}개</h2>
<div class="filters" role="group" aria-label="분류">{btn("", "전체", True)}{"".join(btn(c, c, False) for c in cats)}</div>
<div class="cards" id="grid">{"".join(card(p) for p in rest)}</div></div></section>
<section class="band" id="skills"><div class="wrap">{label("04", "기술")}<h2>주로 쓰는 것들</h2><ul class="skills">{li(P["skills"])}</ul>
<a class="go big" href="{GH}" rel="noopener">GitHub에서 코드 보기</a></div></section></main>
{FOOT}
<script>{{const f=document.querySelector('.filters');f.addEventListener('click',ev=>{{const b=ev.target.closest('button');if(!b)return;
f.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('#grid .card').forEach(c=>c.hidden=!!b.dataset.c&&c.dataset.c!==b.dataset.c)}})}}</script></body></html>
"""


def li(xs):
    return "".join(f"<li>{e(x)}</li>" for x in xs)


def paras(s):
    return "".join(f'<p class="about">{e(x)}</p>' for x in s.split("\n\n"))


def guide(p):
    """준비물을 얻는 방법(guide 칸: title, steps, link, note). 없으면 안 나온다."""
    g = p.get("guide")
    if not g:
        return ""
    t, u = g["link"]
    return f'<h2 id="guide" class="gap">{e(g["title"])}</h2><ol class="steps">{li(g["steps"])}</ol><div class="links"><a class="btn pri" href="{e(safe(u))}" target="_blank" rel="noopener">{e(t)}</a></div><p class="body">{e(g["note"])}</p>'


def how_to(p, num):
    if not p.get("steps"):
        return ""
    return f'<section class="band"><div class="wrap read">{num("사용법")}<h2>이렇게 써요</h2><ol class="steps">{li(p["steps"])}</ol>{guide(p)}</div></section>'


def detail(i, p):
    a, b = p["color"]
    prev, nxt = PS[i - 1], PS[(i + 1) % len(PS)]
    links = "".join(f'<a class="btn{" pri" if k == 0 else ""}" href="{e(u)}"{" download" if is_dl else ""} rel="noopener">{t}</a>'
                    for k, (t, u, is_dl) in enumerate((t, u, is_dl) for t, u, is_dl in [
                        *((f"↓ {t} 바로 받기", safe(u), True) for t, u in p.get("downloads", [])),
                        ("릴리스 보기" if "github.com" in p["site"] and p.get("downloads") else "사이트 열기", safe(p["site"]), False),
                        ("GitHub 보기", safe(p["repo"]), False),
                    ] if u))
    if p.get("guide"):
        links += f'<a class="btn" href="#guide">{e(p["guide"]["title"])}</a>'
    links = f'<div class="links">{links}</div>' if links else ""
    pic = f'<div class="wrap figure">{shot(p, False)}</div>' if p.get("img") else ""
    todo = f'<ul class="todo">{li(p["todo"])}</ul>' if p["todo"] else '<p class="none">정해진 남은 일이 없어요.</p>'
    num = lambda t, c=iter(range(1, 9)): label(f"{next(c):02d}", t)
    when = f'<h3 class="mini">이럴 때 좋아요</h3><ul class="dots">{li(p["when"])}</ul>' if p.get("when") else ""
    notes = f'<h3 class="mini">알아 두세요</h3><ul class="dots">{li(p["notes"])}</ul>' if p.get("notes") else ""
    og_img = f'/img/{p["slug"]}.webp' if p.get("img") else "/img/og.png"
    return head(f'{p["name"]} · {P["name"]}', p["tagline"], f'/p/{p["slug"]}', og_img) + f"""
<main><header class="phero" style="--a:{a};--b:{b}"><div class="wrap"><a class="back" href="/#work">모든 작품</a><div class="pt">{icon(p)}<div><h1>{e(p["name"])}</h1><p class="en">{e(p["en"])}</p></div></div><p class="lead">{e(p["tagline"])}</p>{views(p["slug"])}{links}</div>{pic}</header>
<section class="band"><div class="wrap read">{num("소개")}{paras(p["about"])}{when}
<dl class="facts"><div><dt>상태</dt><dd>{e(p["status"])}</dd></div><div><dt>마지막 작업</dt><dd>{p["date"].replace("-", ".")}</dd></div><div><dt>분류</dt><dd>{e(p["cat"])}</dd></div></dl></div></section>
<section class="band alt"><div class="wrap">{num("기능")}<h2>주요 기능</h2><ul class="feats">{li(p["features"])}</ul></div></section>
{how_to(p, num)}
<section class="band"><div class="wrap read">{num("구조")}<h2>어떻게 돌아가나요</h2><p class="body">{e(p["how"])}</p><ul class="tags">{li(p["tags"])}</ul>{notes}</div></section>
<section class="band alt"><div class="wrap">{num("진행")}<h2>어디까지 왔나요</h2><div class="cols"><div><h3>된 것</h3><ul class="done">{li(p["done"])}</ul></div><div><h3>남은 것</h3>{todo}</div></div></div></section>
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
write(os.path.join(ROOT, "api", "_pages.json"), json.dumps(["home"] + [p["slug"] for p in PS]) + "\n")
print("built", len(PS), "projects")
