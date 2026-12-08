#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
오늘의 돈되는 정보 (MoneyNote) 정적 사이트 빌더.

posts/*.json 을 읽어 아래 파일을 생성합니다.

    index.html
    category/{category}.html
    posts/{slug}.html
    about.html
    404.html
    sitemap.xml
    robots.txt
    rss.xml

사용법
    python3 build.py

새 글을 추가할 때는 posts/ 폴더에 JSON 파일 하나를 만들고 build.py 를 실행한 뒤
커밋·푸시하면 됩니다.
"""

import hashlib
import html
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS_DIR = ROOT / "posts"

SITE_URL = "https://heykyumam-sketch.github.io"
SITE_NAME = "오늘의 돈되는 정보"
SITE_EN = "MoneyNote"
SITE_DESC = "증시·반도체, 지원금·환급, 공모주, 할인·이벤트를 매일 짧게 정리합니다."
KST = timezone(timedelta(hours=9))

PRETENDARD = (
    "https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/variable/"
    "pretendardvariable-dynamic-subset.css"
)

CATEGORIES = {
    "stock": {"name": "증시", "desc": "삼성전자·SK하이닉스와 오늘 시장에서 볼 것만 골라 짧게 정리합니다.", "color": "#1e40af"},
    "ipo": {"name": "공모주", "desc": "청약 일정과 공모가, 주간사를 한 번에 확인합니다.", "color": "#4338ca"},
    "money": {"name": "지원금·환급", "desc": "받을 수 있는데 몰라서 놓치는 돈을 찾습니다.", "color": "#0b7a6b"},
    "deal": {"name": "할인·이벤트", "desc": "마감 전에 챙겨야 할 무료 응모와 할인 소식을 모읍니다.", "color": "#b45309"},
}
CAT_ORDER = ["stock", "ipo", "money", "deal"]

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")

# --------------------------------------------------------------------------- #
# 알리익스프레스 공식 프로모션 배너 (어필리에이트)
#   출처: portals.aliexpress.com > Ad Center > Campaign Banner > Get Link
#   캠페인이 바뀌면 아래 값을 새 캠페인의 배너·링크로 교체하고
#   assets/banners/ 에 이미지를 함께 내려받으면 됩니다.
#   until(종료 시각, KST)이 지나면 자동으로 배너를 내립니다.
# --------------------------------------------------------------------------- #
PROMO = {
    "campaign": "1207-1213 Winter thanks special (for KR)",
    "until": "2026-12-14 17:00",  # KST. 12/13 23:59 PT(미국 태평양시각) 종료 시점
    "label": "AD · 알리익스프레스 이번 주 특가",
    "alt": "알리익스프레스 윈터 땡스 스페셜, 최대 60% 할인 배너",
    "wide": {
        "src": "/assets/banners/ali-1207-winter-kr-725x90.png",
        "w": 725,
        "h": 90,
        "url": "https://s.click.aliexpress.com/e/_c3vhgtVL?bz=725*90",
    },
    "square": {
        "src": "/assets/banners/ali-1207-winter-kr-300x250.png",
        "w": 300,
        "h": 250,
        "url": "https://s.click.aliexpress.com/e/_c3vhgtVL?bz=300*250",
    },
    "note": (
        "이 배너에는 알리익스프레스 어필리에이트 제휴 링크가 포함되어 있으며, "
        "구매 시 일정액의 수수료를 제공받을 수 있습니다. "
        "판매 기간 2026년 12월 7일~13일(미국 태평양시각) 기준입니다."
    ),
}


def promo_anchor(item, variant):
    return (
        '<a class="promo-link promo-%s" href="%s" target="_blank" '
        'rel="noopener noreferrer nofollow sponsored">'
        '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">'
        "</a>"
        % (
            variant,
            html.escape(item["url"], quote=True),
            html.escape(item["src"], quote=True),
            html.escape(PROMO["alt"], quote=True),
            item["w"],
            item["h"],
        )
    )


def promo_banner():
    """진행 중인 알리 캠페인 배너. 판매 기간이 끝나면 빈 문자열을 돌려줍니다."""
    now = datetime.now(KST).strftime("%Y-%m-%d %H:%M")
    if now > PROMO["until"]:
        return ""
    return """<aside class="promo" aria-label="알리익스프레스 프로모션 배너">
  <p class="promo-label">%s</p>
  %s
  %s
  <p class="promo-note">%s</p>
</aside>""" % (
        inline(PROMO["label"]),
        promo_anchor(PROMO["wide"], "wide"),
        promo_anchor(PROMO["square"], "square"),
        inline(PROMO["note"]),
    )


def _asset_version(name):
    path = ROOT / "assets" / name
    if not path.exists():
        return "1"
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


# --------------------------------------------------------------------------- #
# 문자열 도우미
# --------------------------------------------------------------------------- #
def inline(text):
    out = html.escape(text, quote=False)
    out = LINK_RE.sub(
        lambda m: '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
        % (m.group(2), m.group(1)),
        out,
    )
    out = BOLD_RE.sub(lambda m: "<strong>%s</strong>" % m.group(1), out)
    return out


def plain(text):
    text = LINK_RE.sub(lambda m: m.group(1), text)
    return BOLD_RE.sub(lambda m: m.group(1), text)


def kdate(iso):
    return iso.replace("-", ".")


def human_date(iso):
    d = datetime.strptime(iso, "%Y-%m-%d")
    return "%d년 %d월 %d일" % (d.year, d.month, d.day)


def blocks_text(blocks, prose_only=False):
    """본문 글자를 이어 붙입니다. prose_only면 표·구매 버튼처럼 훑어보는 요소는 빼고
    실제로 읽는 문장만 세어 읽는 시간 계산에 씁니다."""
    chunks = []
    for b in blocks:
        t = b.get("type")
        if t in ("p", "h2", "h3", "note", "quote"):
            chunks.append(plain(b.get("text", "")))
        elif t in ("ul", "ol"):
            chunks.extend(plain(x) for x in b.get("items", []))
        elif t == "table" and not prose_only:
            chunks.extend(plain(str(c)) for c in b.get("head", []))
            for row in b.get("rows", []):
                chunks.extend(plain(str(c)) for c in row)
        elif t == "dl":
            for k, v in b.get("items", []):
                chunks.append(plain(k) + " " + plain(v))
        elif t == "cta":
            chunks.append(plain(b.get("text", "")))
            if not prose_only:
                chunks.append(plain(b.get("note", "")))
    return " ".join(chunks)


# --------------------------------------------------------------------------- #
# 본문
# --------------------------------------------------------------------------- #
def render_blocks(blocks):
    parts = []
    h2_count = 0
    for block in blocks:
        kind = block.get("type")
        if kind == "h2":
            h2_count += 1
            parts.append('<h2 id="s%d">%s</h2>' % (h2_count - 1, inline(block["text"])))
        elif kind == "h3":
            parts.append("<h3>%s</h3>" % inline(block["text"]))
        elif kind == "p":
            parts.append("<p>%s</p>" % inline(block["text"]))
        elif kind == "ul":
            parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in block["items"]))
        elif kind == "ol":
            parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x) for x in block["items"]))
        elif kind == "table":
            heads = block["head"]
            head_html = "".join(
                '<th scope="col">%s</th>' % inline(str(c)) for c in heads
            )
            trs = []
            for row in block["rows"]:
                tds = []
                for i, cell in enumerate(row):
                    label = heads[i] if i < len(heads) else ""
                    tds.append(
                        '<td role="cell" data-label="%s">%s</td>'
                        % (html.escape(str(label), quote=True), inline(str(cell)))
                    )
                trs.append('<tr role="row">%s</tr>' % "".join(tds))
            cap = block.get("caption")
            cap_html = "<caption>%s</caption>" % inline(cap) if cap else ""
            parts.append(
                '<div class="table-wrap"><table role="table">%s'
                '<thead role="rowgroup"><tr role="row">%s</tr></thead>'
                '<tbody role="rowgroup">%s</tbody></table></div>'
                % (cap_html, head_html, "".join(trs))
            )
        elif kind == "note":
            parts.append(
                '<div class="callout"><span class="callout-label">%s</span><p>%s</p></div>'
                % (inline(block.get("label", "참고")), inline(block["text"]))
            )
        elif kind == "quote":
            parts.append("<blockquote><p>%s</p></blockquote>" % inline(block["text"]))
        elif kind == "dl":
            rows = "".join(
                '<div class="dl-row"><dt>%s</dt><dd>%s</dd></div>' % (inline(k), inline(v))
                for k, v in block["items"]
            )
            parts.append('<dl class="dl">%s</dl>' % rows)
        elif kind == "figure":
            caption = block.get("caption")
            parts.append(
                '<figure class="post-figure">\n  <img src="%s" alt="%s" loading="lazy" decoding="async" width="%d" height="%d">%s\n</figure>'
                % (
                    html.escape(block["src"], quote=True),
                    html.escape(block.get("alt", ""), quote=True),
                    int(block.get("width", 1000)),
                    int(block.get("height", 1000)),
                    '<figcaption>%s</figcaption>' % inline(caption) if caption else "",
                )
            )
        elif kind == "cta":
            text_html = (                '<p class="cta-text">%s</p>' % inline(block["text"]) if block.get("text") else ""
            )
            note_html = (
                '<p class="cta-note">%s</p>' % inline(block["note"]) if block.get("note") else ""
            )
            parts.append(
                '<div class="cta">\n  %s\n  <a class="cta-btn" href="%s" target="_blank" '
                'rel="noopener noreferrer nofollow sponsored">%s</a>\n  %s\n</div>'
                % (text_html, html.escape(block["url"], quote=True), inline(block.get("label", "상품 보기")), note_html)
            )
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# 공통 레이아웃
# --------------------------------------------------------------------------- #
def nav(active=""):
    links = [
        ("", "전체"),
        ("category/stock.html", "증시"),
        ("category/ipo.html", "공모주"),
        ("category/money.html", "지원금·환급"),
        ("category/deal.html", "할인·이벤트"),
        ("about.html", "소개"),
    ]
    out = []
    for href, label in links:
        cls = ' class="active"' if href == active.lstrip("/") else ""
        out.append('<a href="/%s"%s>%s</a>' % (href, cls, label))
    return "".join(out)


def header(active=""):
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/index.html" aria-label="{SITE_NAME} 홈">
      <strong>{SITE_NAME}</strong><span>{SITE_EN}</span>
    </a>
    <nav class="site-nav" aria-label="주요 메뉴">{nav(active)}</nav>
  </div>
</header>"""


def footer():
    year = datetime.now(KST).year
    return f"""<footer class="site-footer">
  <div class="wrap">
    <nav class="footer-nav" aria-label="바닥글 메뉴">
      <a href="/index.html">전체 글</a>
      <a href="/category/stock.html">증시</a>
      <a href="/category/ipo.html">공모주</a>
      <a href="/category/money.html">지원금·환급</a>
      <a href="/category/deal.html">할인·이벤트</a>
      <a href="/about.html">소개·운영 정보</a>
    </nav>
    <p>본 사이트는 정보 제공 목적이며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다.</p>
    <p>일정·금액·경품은 작성 시점의 공개 자료를 기준으로 하며, 주최 기관의 사정에 따라 변경되거나 조기 종료될 수 있습니다. 응모·투자·환급 신청 전에 공식 안내를 확인하세요.</p>
    <p class="copyright">© {year} {SITE_NAME} · 운영 {SITE_EN} 편집실</p>
  </div>
</footer>"""


def shell(title, description, inner, canonical, active="", extra_head="", body_class=""):
    full_title = title if title.startswith(SITE_NAME) else f"{title} · {SITE_NAME}"
    head = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="ip-CpsrQwvfGQnY3Zb2mhHhca0gN0wm1s6WBwv_kbqA" />
<meta name="naver-site-verification" content="6e72f4d5dd7e429c594a4f5d1f7830b89e046c51" />
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{html.escape(full_title)}">
<meta name="twitter:description" content="{html.escape(description)}">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{PRETENDARD}">
<link rel="stylesheet" href="/assets/style.css?v={_asset_version('style.css')}">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}" href="/rss.xml">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2317181c'/%3E%3Ctext x='32' y='44' font-size='34' font-family='sans-serif' font-weight='700' fill='%23ffffff' text-anchor='middle'%3E%E2%82%A9%3C/text%3E%3C/svg%3E">
{extra_head}</head>
<body class="{body_class}">
<main>
{header(active)}
{inner}
</main>
{footer()}
<script src="/assets/app.js?v={_asset_version('app.js')}" defer></script>
</body>
</html>
"""
    return head


# --------------------------------------------------------------------------- #
# 리스트
# --------------------------------------------------------------------------- #
def item(post):
    cat = CATEGORIES[post["category"]]
    search = " ".join([post["title"], post["summary"], cat["name"]] + post.get("tags", [])).lower()
    return f"""<article class="item" data-post data-cat="{post['category']}" data-search="{html.escape(search, quote=True)}">
  <a href="/posts/{post['slug']}.html">
    <div class="item-meta"><span class="cat" style="color:{cat['color']}">{cat['name']}</span><time datetime="{post['date']}">{kdate(post['date'])}</time></div>
    <h3>{html.escape(post['title'])}</h3>
    <p>{html.escape(post['summary'])}</p>
  </a>
</article>"""


def toolbar(keys):
    chips = ['<button type="button" class="chip is-on" data-filter="all">전체</button>']
    for key in CAT_ORDER:
        if key in keys:
            chips.append(
                '<button type="button" class="chip" data-filter="%s">%s</button>'
                % (key, CATEGORIES[key]["name"])
            )
    return f"""<div class="filters">
  <div class="chips" role="group" aria-label="카테고리">{''.join(chips)}</div>
  <label class="search">
    <input id="q" type="search" inputmode="search" placeholder="검색" aria-label="글 검색">
  </label>
</div>
<p class="result-note" id="result-note" aria-live="polite"></p>"""


EMPTY = """<div class="empty" id="empty" hidden>
  <p class="empty-title">찾는 글이 없습니다</p>
  <p>다른 단어로 검색하거나 ‘전체’로 돌아가 보세요.</p>
</div>"""


def build_index(posts):
    today = datetime.now(KST).strftime("%Y-%m-%d")
    counts = {k: sum(1 for p in posts if p["category"] == k) for k in CAT_ORDER}
    intro = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">매일 아침, 돈 되는 정보만</p>
    <h1>놓치면 아까운 돈,<br>오늘 챙길 것부터</h1>
    <p class="lead">오늘 아침에 챙길 것만 골라 짧게 정리했습니다. 마감이 가까운 것부터 읽고 바로 움직이면 됩니다.</p>
    <p class="meta-line">{human_date(today)} 기준 · 글 {len(posts)}편</p>
  </div>
</section>"""

    listing = f"""<section class="listing">
  <div class="wrap">
    {toolbar({k: v for k, v in counts.items() if v})}
    <div class="list" id="grid">
{chr(10).join(item(p) for p in posts)}
    </div>
    {EMPTY}
    {promo_banner()}
  </div>
</section>"""
    return shell(
        f"{SITE_NAME} · 증시·지원금·공모주·할인 정보",
        SITE_DESC,
        intro + listing,
        SITE_URL + "/",
    )


def build_category(posts, key):
    cat = CATEGORIES[key]
    items = [p for p in posts if p["category"] == key]
    intro = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow"><a href="/index.html">전체 글</a></p>
    <h1>{cat['name']}</h1>
    <p class="lead">{cat['desc']}</p>
    <p class="meta-line">글 {len(items)}편</p>
  </div>
</section>"""
    listing = f"""<section class="listing">
  <div class="wrap">
    {toolbar({key: len(items)})}
    <div class="list" id="grid">
{chr(10).join(item(p) for p in items)}
    </div>
    {EMPTY}
    {promo_banner()}
  </div>
</section>"""
    return shell(
        f"{cat['name']} · {SITE_NAME}",
        f"{cat['name']} 정보 {len(items)}편. {cat['desc']}",
        intro + listing,
        f"{SITE_URL}/category/{key}.html",
        active=f"category/{key}.html",
    )


# --------------------------------------------------------------------------- #
# 글
# --------------------------------------------------------------------------- #
def related_posts(post, posts, limit=3):
    others = [p for p in posts if p["slug"] != post["slug"]]
    same = [p for p in others if p["category"] == post["category"]]
    rest = [p for p in others if p["category"] != post["category"]]
    return (same + rest)[:limit]


def build_post(post, posts):
    cat = CATEGORIES[post["category"]]
    body = render_blocks(post["blocks"])

    sources = ""
    if post.get("sources"):
        rows = "".join(
            '<li><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></li>'
            % (html.escape(url, quote=True), html.escape(label))
            for label, url in post["sources"]
        )
        sources = f"""<section class="sources">
  <h2>자료 출처</h2>
  <ul>{rows}</ul>
  <p class="sources-note">확인일 {human_date(post.get('checked', post['date']))}. 수치는 위 공식 페이지에서 확인한 값이며, 이후 변경될 수 있습니다.</p>
</section>"""

    rel_items = "".join(
        f"""<div class="related-item">
  <a href="/posts/{p['slug']}.html">
    <div class="r-meta">{CATEGORIES[p['category']]['name']}</div>
    <div class="r-title">{html.escape(p['title'])}</div>
    <p class="r-sum">{html.escape(p['summary'])}</p>
  </a>
</div>"""
        for p in related_posts(post, posts)
    )

    updated = ""
    if post.get("updated") and post["updated"] != post["date"]:
        updated = f'<span>수정 {kdate(post["updated"])}</span>'

    jsonld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "NewsArticle",
            "headline": post["title"],
            "description": post["summary"],
            "datePublished": post["date"] + "T08:00:00+09:00",
            "dateModified": (post.get("updated") or post["date"]) + "T08:00:00+09:00",
            "inLanguage": "ko-KR",
            "articleSection": cat["name"],
            "mainEntityOfPage": {"@type": "WebPage", "@id": f"{SITE_URL}/posts/{post['slug']}.html"},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
        },
        ensure_ascii=False,
    )

    inner = f"""<article class="post">
  <div class="wrap post-wrap">
    <header class="post-head">
      <p class="post-kicker">{cat['name']}</p>
      <h1>{html.escape(post['title'])}</h1>
      <p class="post-summary">{html.escape(post['summary'])}</p>
      <div class="post-meta">
        <time datetime="{post['date']}">{human_date(post['date'])}</time>
        {updated}
        <span>읽는 시간 {post['reading']}분</span>
      </div>
    </header>
    <div class="post-body">
{body}
    </div>
    {sources}
    <p class="post-disclaimer">이 글은 공개된 공식 자료를 정리한 정보입니다. 최종 판단과 신청은 본인 책임으로 진행해 주세요.</p>
    <section class="related" aria-label="이어서 읽기">
      <p class="related-title">이어서 읽기</p>
      <p class="related-desc">지금 챙길 수 있는 것들만 골랐습니다.</p>
      <div class="related-list">{rel_items}</div>
    </section>
    {promo_banner()}
    <p class="back-home"><a href="/index.html">← 전체 글 보기</a></p>
  </div>
</article>"""

    return shell(
        post["title"],
        post.get("seo_description", post["summary"]),
        inner,
        f"{SITE_URL}/posts/{post['slug']}.html",
        active=f"category/{post['category']}.html",
        extra_head='<script type="application/ld+json">%s</script>\n' % jsonld,
        body_class="page-post",
    )


def build_about(posts):
    inner = f"""<section class="intro">
  <div class="wrap">
    <p class="eyebrow">소개</p>
    <h1>돈 되는 정보는<br>짧고 정확하게</h1>
    <p class="lead">{SITE_NAME}은 지원금·환급, 공모주 청약 일정, 카드·공공기관 이벤트를 매일 정리하는 생활 금융 정보 사이트입니다.</p>
  </div>
</section>
<section class="wrap prose">
  <h2>무엇을 다루나요</h2>
  <p><strong>공모주</strong>는 그달의 청약 일정과 희망·확정 공모가, 주간사를 표로 정리합니다. <strong>지원금·환급</strong>은 신청하지 않으면 사라지는 제도와 조회 방법을 찾아 안내합니다. <strong>할인·이벤트</strong>는 마감일이 있는 무료 응모와 카드 혜택 중 실제로 참여할 만한 것만 골라 담습니다.</p>

  <h2>어떻게 쓰나요</h2>
  <p>모든 글은 주최 기관의 공식 페이지에서 기간·금액·참여 방법을 직접 확인한 뒤 작성합니다. 확인한 날짜와 출처 링크를 글마다 함께 남기며, 숫자는 확인된 값만 씁니다. 확인되지 않은 내용은 쓰지 않습니다.</p>
  <p>제도와 이벤트는 예고 없이 바뀌거나 조기 마감될 수 있습니다. 글에 적힌 날짜는 확인 시점의 기준이므로, 실제 응모·신청 전에는 공식 안내를 한 번 더 확인해 주세요.</p>

  <h2>운영 정보</h2>
  <dl class="dl">
    <div class="dl-row"><dt>사이트명</dt><dd>{SITE_NAME} ({SITE_EN})</dd></div>
    <div class="dl-row"><dt>성격</dt><dd>개인이 운영하는 정보 정리 사이트</dd></div>
    <div class="dl-row"><dt>발행 주기</dt><dd>평일 하루 1편 내외, 일정표는 매달 갱신</dd></div>
    <div class="dl-row"><dt>현재 글</dt><dd>{len(posts)}편</dd></div>
    <div class="dl-row"><dt>운영</dt><dd>{SITE_EN} 편집실</dd></div>
    <div class="dl-row"><dt>문의·정정</dt><dd>글에 표시된 주최 기관의 공식 창구를 통해 접수하며, 자체 문의 창구는 준비되는 대로 이 페이지에 안내합니다.</dd></div>
  </dl>

  <h2>광고와 링크</h2>
  <p>본 사이트는 정보 제공을 목적으로 하며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다. 수수료 여부가 글의 내용이나 평가에 영향을 주지 않습니다.</p>

  <h2>투자 정보 안내</h2>
  <p>공모주 청약, 환급금 신청 등 금융 관련 내용은 일반적인 정보 제공일 뿐 투자 권유나 금융 자문이 아닙니다. 공모주는 상장 후 주가가 공모가 아래로 떨어질 수 있으며, 원금 손실이 발생할 수 있습니다. 모든 결정과 그 결과는 본인에게 있습니다.</p>
  <p class="prose-note">개인정보(이름, 연락처, 주민등록번호 등)는 사이트 어디에도 게시하지 않습니다. 글에 표시된 전화번호는 기관 대표 상담번호입니다.</p>
</section>"""
    return shell(
        "소개·운영 정보",
        f"{SITE_NAME} 소개와 운영 정보, 광고·투자 정보 관련 안내입니다.",
        inner,
        SITE_URL + "/about.html",
        active="about.html",
    )


def build_404():
    inner = """<section class="intro">
  <div class="wrap">
    <p class="eyebrow">404</p>
    <h1>페이지를 찾을 수 없습니다</h1>
    <p class="lead">주소가 바뀌었거나 삭제된 글일 수 있습니다.</p>
    <p><a class="btn" href="/index.html">전체 글 보기</a></p>
  </div>
</section>"""
    return shell(
        "페이지를 찾을 수 없습니다",
        "요청한 페이지를 찾을 수 없습니다.",
        inner,
        SITE_URL + "/404.html",
    ).replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')


def build_sitemap(posts):
    today = datetime.now(KST).strftime("%Y-%m-%d")
    urls = [(SITE_URL + "/", today, "1.0"), (SITE_URL + "/about.html", today, "0.3")]
    for key in CAT_ORDER:
        urls.append((f"{SITE_URL}/category/{key}.html", today, "0.6"))
    for p in posts:
        urls.append((f"{SITE_URL}/posts/{p['slug']}.html", p.get("updated") or p["date"], "0.8"))
    body = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>%s</priority>\n  </url>"
        % u
        for u in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body
        + "\n</urlset>\n"
    )


def build_rss(posts):
    now = datetime.now(KST).strftime("%a, %d %b %Y %H:%M:%S +0900")
    items = []
    for p in posts[:20]:
        items.append(
            """    <item>
      <title>%s</title>
      <link>%s/posts/%s.html</link>
      <guid isPermaLink="true">%s/posts/%s.html</guid>
      <pubDate>%s</pubDate>
      <category>%s</category>
      <description>%s</description>
    </item>"""
            % (
                html.escape(p["title"]),
                SITE_URL,
                p["slug"],
                SITE_URL,
                p["slug"],
                datetime.strptime(p["date"], "%Y-%m-%d")
                .replace(hour=8, tzinfo=KST)
                .strftime("%a, %d %b %Y 08:00:00 +0900"),
                html.escape(CATEGORIES[p["category"]]["name"]),
                html.escape(p["summary"]),
            )
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0"><channel>\n'
        f"  <title>{SITE_NAME}</title>\n"
        f"  <link>{SITE_URL}/</link>\n"
        f"  <description>{html.escape(SITE_DESC)}</description>\n"
        "  <language>ko</language>\n"
        f"  <lastBuildDate>{now}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n</channel></rss>\n"
    )


def load_posts():
    posts = []
    for path in sorted(POSTS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["reading"] = max(2, round(len(blocks_text(data["blocks"], prose_only=True)) / 550))
        posts.append(data)
    posts.sort(key=lambda d: (d["date"], d.get("updated", d["date"]), d["slug"]), reverse=True)
    return posts


def main():
    posts = load_posts()
    if not posts:
        raise SystemExit("posts/ 폴더에 글이 없습니다.")

    (ROOT / "index.html").write_text(build_index(posts), encoding="utf-8")

    cat_dir = ROOT / "category"
    cat_dir.mkdir(exist_ok=True)
    for key in CAT_ORDER:
        (cat_dir / f"{key}.html").write_text(build_category(posts, key), encoding="utf-8")

    post_dir = ROOT / "posts"
    for old in post_dir.glob("*.html"):
        old.unlink()
    for p in posts:
        (post_dir / f"{p['slug']}.html").write_text(build_post(p, posts), encoding="utf-8")

    (ROOT / "about.html").write_text(build_about(posts), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(build_sitemap(posts), encoding="utf-8")
    (ROOT / "rss.xml").write_text(build_rss(posts), encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE_URL, encoding="utf-8"
    )

    print("빌드 완료: 글 %d편" % len(posts))


if __name__ == "__main__":
    main()
