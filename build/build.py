#!/usr/bin/env python3
"""python3 build/build.py  ->  index.html, 404.html, <주소>/index.html 을 새로 만든다."""
import html, json, os, re, hashlib
from home import *
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
import sys; P = json.load(open(H + '/projects.json', encoding='utf8')); ST = json.load(open(H + '/stage.json', encoding='utf8'))
SITE = 'https://oliviayeonsoo.github.io/portfolio/'
e = lambda s: html.escape(s, quote=True)
br = lambda s: e(s).replace('\n', '<br>')
ver = lambda p: hashlib.md5(open(R + '/' + p, 'rb').read()).hexdigest()[:8]

def md(s):
    s = e(s)
    s = re.sub(r'\{\{(.+?)\}\}', r'<small>\1</small>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)

def head(title, desc, up, path, img):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}assets/img/{img}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="{up}assets/img/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/fonts/NEXONLv1GothicRegular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css?v={ver('assets/style.css')}">
</head>'''

def menu(up, now=''):
    g = ''
    for h, i, items in MENU:
        g += f'<div class="g g-{i}"><a class="gh" href="{up}#{i}" data-sec="{i}">{e(h)}</a><ul>' + ''.join(f'<li><a href="{up}{s}/"' + (' aria-current="page"' if s == now else ' class="now-in"' if UNDER.get(now) == s else '') + f'>{e(n)}</a></li>' for n, s in items) + '</ul></div>'
    return g

def side(up, now=''):
    back = f'<a class="back" href="{up}" data-back="{now}"><i class="i-back"></i>뒤로가기</a>' if now else ''
    return f'''<header class="bar">{back or f'<a class="me" href="{up}"><b>공연수</b> YeonSoo Kong</a>'}<button class="ham" aria-label="목록 열기" aria-expanded="false" aria-controls="side"><i></i></button></header>
<aside class="side" id="side">
<a class="me" href="{up}"><b>공연수</b> YeonSoo Kong</a>
<nav aria-label="프로젝트 목록">{menu(up, now)}</nav>
<div class="foot">
<div class="cal"><button class="calh" aria-expanded="false">일정 잡기<i class="plus"></i></button><div class="fold"><div class="calb" data-href="{BOOKING}"></div></div></div>
<p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><br><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></p>
</div>
</aside>''' + (back.replace('class="back"', 'class="back pc"') if now else '')

n = lambda v: f'{v:g}'
def vars_(p, a): return ';'.join(f'--{a}{k}:{n(v)}' for k, v in zip('xylt', p[:4])) + f';--{a}r:{n(-p[4])}'

def sz(v):
    a = re.search(r'width="(\d+)" height="(\d+)"', v); return f'--sw:{a[1]};--sh:{a[2]}'

def stage():
    bk = cov = info = ''
    for i, b in enumerate(ST['books']):
        c = BOOKS[b['name']]; slug = b['slug']; name = c[5]
        inpc, inmo = b['pct'][2] > 125, b['mot'][2] > 70
        bk += f'<button class="bk{" tp" if inpc else ""}{" tm" if inmo else ""}" data-i="{i}" aria-label="{e(name)}" style="--i:{i};--c:{b["color"]};{sz(b["svg"])};{vars_(b["pc"],"p")};{vars_(b["mo"],"m")};{vars_(b["pct"],"q")};{vars_(b["mot"],"n")}">{re.sub(chr(60)+"svg ", chr(60)+"svg aria-hidden=true ", b["svg"], count=1)}</button>'
        art = f'<b class="ln">{c[2][1:]}</b>' if c[2].startswith('*') else f'<img src="assets/img/{c[2]}.webp" alt="" loading="lazy">' if c[2] else ''
        cov += f'<div class="cv{" long" if i == 15 else ""}" data-i="{i}" style="--c:{c[0]};--k:{c[1]}">{art}<span><b>{br(c[3])}</b>{br(c[4])}</span></div>'
        go = f'<a href="{slug}/">자세히 보기</a>' if slug else ''
        info += f'<div class="inf" data-i="{i}"><h2>{e(name)}</h2><p>{br(c[6])}</p><div><button data-close>책 덮기</button>{go}</div></div>'
    tl = ''
    for k in ('pc', 'mo'):
        tl += f'<div class="tl {k}" aria-hidden="true">' + ''.join(f'<i class="{t}" style="--x:{n(x)};--y:{n(y)};--w:{n(w)};--h:{n(h)}">{e(s)}</i>' for t, x, y, w, h, s in ST['tl'][k]) + '</div>'
    acc = ''
    for h, c, rows in PROFILE:
        li = ''.join('<li class="' + ('aw' if h == '수상' else '') + f'"><span><b>{e(a)}</b>' + (f'<em>{e(m)}</em>' if m else '') + '</span>' + (f'<time>{e(d)}</time>' if d else '') + '</li>' for a, m, d in rows)
        acc += f'<section><button aria-expanded="false"><b>{e(h)}</b> {c}<i></i></button><div class="fold"><ul>{li}</ul></div></section>'
    return f'''<section class="hero" id="top" aria-label="첫 화면">
<div class="stage" data-mode="shelf"><div class="scene">
<h1>공학부터 경영, 디자인을 아우르며<br>기획부터 구현까지 이끄는 기획자,<br><b>공연수</b>라고 합니다.</h1>
<div class="tog" role="group" aria-label="보기 바꾸기"><button aria-pressed="true" data-m="shelf">책장</button><button aria-pressed="false" data-m="time">타임라인</button></div>
<i class="shelf"></i>{tl}{bk}
<button class="cover" aria-label="공연수 프로필 펼치기"><img src="assets/img/me-cover.webp" alt=""><b>공연수</b><span>눌러서 프로필 펼치기</span></button>{cov}{info}
</div>
<div class="prof" role="dialog" aria-label="공연수 프로필" inert>
<button class="por" aria-pressed="false"><picture><source media="(max-width:999px)" srcset="assets/img/me-draw-m.webp"><img src="assets/img/me-draw.webp" alt="공연수 일러스트" loading="lazy"></picture><picture class="real"><source media="(max-width:999px)" srcset="assets/img/me-photo-m.webp"><img src="assets/img/me-photo.webp" alt="공연수 사진" loading="lazy"></picture><span>눌러서 실제 모습 보기</span></button>
<div class="who"><b>공연수</b>서울과학기술대학교<br>기술경영대학 GTM 전공,<br>산업공학과 복수전공</div>
<div class="acc">{acc}</div><button class="x" aria-label="프로필 덮기"></button></div>
</div>
<div class="belt" aria-label="함께한 곳"><div>{logos()}{logos(True)}</div></div>
</section>'''

def logos(dup=False):
    return '<ul' + (' aria-hidden="true"' if dup else '') + '>' + ''.join(f'<li><img src="assets/img/logo-{k}.{"svg" if k == "deloitte" else "webp"}" alt="{"" if dup else e(a)}" style="height:{h}px"></li>' for k, a, w, h in LOGOS) + '</ul>'

def home():
    cu = ''.join(f'''<li style="--c:{c};--k:{k}"{' class="on"' if i == 0 else ''}><a href="{s}/"><span class="nm"><b>{e(co)}</b><span>{e(pj)}</span></span><span class="bd"><span><img src="assets/img/{im}.webp" alt="" loading="lazy"><span class="tx"><b>{e(t)}</b><span>{e(d)}</span><em>{e(a)}<i class="i-go"></i></em></span></span></span></a></li>''' for i, (s, c, k, im, co, pj, t, d, a) in enumerate(CURTAIN))
    et = ''.join(f'<li><a href="{s}/"><b>{e(a)}</b><span>{e(b)}</span></a></li>' for s, a, b in ETC)
    ph = ''.join(f'<div class="ph{" on" if i == 0 else ""}{"" if im else " plain"}">' + (f'<img src="assets/img/{im}.webp" alt="" loading="lazy">' if im else '') + f'<strong lang="{l}">{br(t)}</strong></div>' for i, (s, im, t, l, *_) in enumerate(EVENTS))
    ev = ''.join(f'<li{" class=on" if i == 0 else ""}><a href="{s}/"><b>{e(nm)}</b>' + (f'<span class="host">{e(h)}</span>' if h else '') + f'<span>{e(r)}</span></a></li>' for i, (s, _, _, _, nm, h, r) in enumerate(EVENTS))
    re_ = ''.join(f'<li><button aria-expanded="false">{e(f)}<i class="plus"></i></button><div class="fold"><div>' + ''.join(f'<a href="{s}/" style="--c:{c}"><b>{e(t)}</b></a>' for s, c, t in rs) + '</div></div></li>' for f, rs in RESEARCH)
    return head('공연수 YeonSoo Kong | 기획자 포트폴리오', '공학부터 경영, 디자인을 아우르며 기획부터 구현까지 이끄는 기획자, 공연수라고 합니다.', '', '', 'og.jpg') + f'''
<body class="home">
{side('')}
<main>
{stage()}
<section class="sec s-work" id="work"><div class="panel"><h2><span>기업 및 기관</span></h2><ul class="cur">{cu}</ul><ul class="etc">{et}</ul></div></section>
<section class="sec s-stage" id="stage"><div class="panel"><h2><span>아나운서 및 통역</span></h2><div class="phs" aria-live="polite">{ph}</div><ul class="ev">{ev}</ul></div></section>
<section class="sec s-research" id="research"><div class="panel"><h2><span>학술 연구</span></h2><ul class="re">{re_}</ul></div></section>
</main>
<script src="assets/main.js?v={ver('assets/main.js')}" defer></script>
</body>
</html>
'''

def deck(b, first):
    d = b['slides']; c = b.get('n') or len([x for x in os.listdir(f'{R}/assets/slides/{d}') if x.endswith('.webp')])
    im = ''.join(f'<li><button aria-label="{i}번째 슬라이드 크게 보기"><img src="../assets/slides/{d}/{i:02d}.webp" width="1200" height="675" alt="{e(b["cap"])} {i}쪽"' + ('' if first and i < 3 else ' loading="lazy"') + '></button></li>' for i in range(1, c + 1))
    nav = '<button class="pv" aria-label="이전 슬라이드" disabled><i></i></button><button class="nx" aria-label="다음 슬라이드"><i></i></button>' if c > 1 else ''
    return f'<div class="deck"><ul>{im}</ul><p>{nav}<span><b>1</b> / {c}</span><em>{e(b["cap"])}</em></p></div>'

def soon(b):
    return f'<figure class="soon"><div><img src="../assets/img/{b["soon"]}.webp" width="1200" height="675" alt=""><span lang="en">Coming Soon</span></div><figcaption>{e(b["cap"])}</figcaption></figure>'

def demo(b):
    return '<div class="demo"><span>시연 링크</span>' + ''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in b['demo']) + '</div>'

def pamphlet(b):
    d = b['pamphlet']
    im = lambda s, i: f'<img class="{"out" if s == "outer" else "in"}" data-n="{i}" src="../assets/pamphlet/{d}/{s}-{i}.webp?v={ver(f"assets/pamphlet/{d}/{s}-{i}.webp")}" alt="팜플렛 {"겉면" if s == "outer" else "안면"} {i}칸" draggable="false">'
    pn = lambda c, o, n, kid='': f'<div class="pn {c}">{im("outer", o)}{im("inner", n)}{kid}</div>'
    return ('<div class="pam"><div class="view"><div class="sheet">' + pn('c', 3, 1, pn('b', 2, 2, pn('f', 1, 3))) + '</div>'
            '<div class="one"><img alt=""><img class="in" alt=""></div></div>'
            '<p><button class="pv" aria-label="이전 칸"><i></i></button><button class="nx" aria-label="다음 칸"><i></i></button><span class="no"></span>'
            '<button class="pill go">펼치기</button><button class="pill shut" hidden>접기</button><em>팜플렛</em></p><span class="sr" aria-live="polite"></span></div>')

def top(b):
    return demo(b) if 'demo' in b else soon(b) if 'soon' in b else pamphlet(b) if 'pamphlet' in b else deck(b, True)

def block(b, slug):
    if 'slides' in b: return deck(b, False)
    if 'h3' in b: return f'<h3>{e(b["h3"])}</h3>'
    if 'h4' in b: return f'<h4>{e(b["h4"])}</h4>'
    if 'note' in b: return f'<p class="note">{md(b["note"])}</p>'
    if 'p' in b:
        t = b['p']
        if t.startswith('- '): return '<ul class="li">' + ''.join(f'<li>{md(x[2:])}</li>' for x in t.split('\n')) + '</ul>'
        return f'<p>{md(t)}</p>'
    if 'quote' in b: return f'<blockquote><p>{e(b["quote"][0])}</p><footer>{e(b["quote"][1])}</footer></blockquote>'
    if 'photo' in b:
        im = PHOTOS.get(b['photo'])
        return f'<img class="shot" src="../assets/img/{im}.webp" alt="행사 현장 사진" loading="lazy">' if im else ''
    if 'chart' in b:
        c = b['chart']; m = max(r[2] for r in c['rows'])
        lg = '<span>' + ''.join(f'<i style="--c:{k}"></i>{e(a)}' for a, k in c['legend']) + '</span>' if c['legend'] else ''
        last = ''; rows = ''; names = {k: a for a, k in c['legend']}
        for a, v, w, k in c['rows']:
            last = a or last
            rows += f'<tr><th scope="row"{"" if a else " class=sr"}>{e(a or last)}{"<span class=sr> " + e(names[k]) + "</span>" if k in names else ""}</th><td><i style="--w:{w / m * 100:.1f}%;--c:{k}"></i></td><td><b>{e(v)}</b></td></tr>'
        return f'<figure class="chart"><figcaption><b>{e(c["title"])}</b>{lg}</figcaption><table>{rows}</table></figure>'
    if 'table' in b:
        t = b['table']; h = [x.strip('*') for x in t[0]]; k = len(h)
        ln = [max(4, min(26, max(len(re.sub(r'\*\*|\{\{.*?\}\}', '', r[j])) for r in t))) for j in range(k)]
        cols = ''.join(f'<col style="width:{x / sum(ln) * 100:.1f}%">' for x in ln)
        wide = ' wide' if k > 3 else ''
        return f'<div class="tb{wide}" tabindex="0"><table><colgroup>{cols}</colgroup><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{md(x)}</td>' for x in r) + '</tr>' for r in t[1:]) + '</tbody></table></div>'
    raise ValueError(b)

DESC = {s: d for s, *_, d, _ in CURTAIN}; DESC.update(META)
OG = {s: im + '.jpg' for s, _, _, im, *_ in CURTAIN}; OG.update({'supply-chain-risk': 'cover-risk.jpg', 'cosmetic-reports': 'cover-cosmetic.jpg', 'tilt-scroll': 'cover-tilt.jpg', 'mytra-warehouse': 'cover-mytra.jpg', 'ritz-carlton': 'cover-ritz.jpg'})

def detail(p):
    pam = any('pamphlet' in b for b in p['blocks']); s = p['slug']; desc = DESC.get(s) or ', '.join(v for _, v in p['info'])
    dl = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in p['info'])
    bd = ''.join(f'<li>{e(x)}</li>' for x in p['badges'])
    secs = ''.join(f'<section><h2>{e(x["h"])}</h2><div>' + ''.join(block(b, s) for b in x['blocks']) + '</div></section>' for x in p['sections'])
    return head(f'{p["title"]} | 공연수 포트폴리오', desc, '../', s + '/', OG.get(s, 'og.jpg')).replace('</head>', f'''<link rel="stylesheet" href="../assets/pamphlet.css?v={ver('assets/pamphlet.css')}">
</head>''' if pam else '</head>') + f'''
<body class="detail c-{p['cat']}">
{side('../', s)}
<main><article class="win">
<header><p>{e(p['org'])}</p><h1{' class="long"' if len(p['title']) > 40 else ''}>{e(p['title'])}</h1><div class="meta"><dl>{dl}</dl>{f'<ul>{bd}</ul>' if bd else ''}</div></header>
{''.join(top(b) for b in p['blocks'])}
{secs}
</article></main>
<script src="../assets/main.js?v={ver('assets/main.js')}" defer></script>{f"""
<script src="../assets/pamphlet.js?v={ver('assets/pamphlet.js')}" defer></script>""" if pam else ''}
</body>
</html>
'''

def w(p, t):
    os.makedirs(os.path.dirname(R + '/' + p) or R, exist_ok=True); open(R + '/' + p, 'w', encoding='utf8').write(t)
w('index.html', home())
for p in P: w(p['slug'] + '/index.html', detail(p))
w('404.html', head('없는 페이지 | 공연수 포트폴리오', '주소가 바뀌었거나 없는 페이지입니다.', '/portfolio/', '', 'og.jpg').replace('<meta name="theme', '<meta name="robots" content="noindex"><meta name="theme') + '<body class="nf"><main><h1>없는 페이지예요</h1><p>주소가 바뀌었거나 없는 페이지입니다.</p><a href="/portfolio/">포트폴리오 홈으로</a></main></body></html>\n')
print(len(P) + 2, 'pages')
