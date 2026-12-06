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
커밋·푸시하면 됩니다. 기존 글을 고칠 때도 같은 방식으로 다시 빌드하면 됩니다.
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
SITE_DESC = "지원금·환급, 공모주, 할인·이벤트를 매일 정리하는 생활 금융 정보 사이트입니다."
KST = timezone(timedelta(hours=9))

CATEGORIES = {
    "ipo": {
        "name": "공모주",
        "desc": "청약 일정과 공모가, 주간사를 한 번에 확인합니다.",
        "color": "#4338ca",
    },
    "money": {
        "name": "지원금·환급",
        "desc": "받을 수 있는데 몰라서 놓치는 돈을 찾습니다.",
        "color": "#0f766e",
    },
    "deal": {
        "name": "할인·이벤트",
        "desc": "마감 전에 챙겨야 할 무료 응모와 할인 소식을 모읍니다.",
        "color": "#b45309",
    },
}
CAT_ORDER = ["ipo", "money", "deal"]


def _asset_version(name):
    path = ROOT / "assets" / name
    if not path.exists():
        return "1"
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")


# --------------------------------------------------------------------------- #
# 문자열 도우미
# --------------------------------------------------------------------------- #
def inline(text):
    """문단 안의 **굵게**, [링크](주소) 표기를 HTML 로 바꿉니다."""
    out = html.escape(text, quote=False)
    out = LINK_RE.sub(
        lambda m: '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
        % (m.group(2), m.group(1)),
        out,
    )
    out = BOLD_RE.sub(lambda m: "<strong>%s</strong>" % m.group(1), out)
    return out


def plain(text):
    """검색·요약용 순수 텍스트."""
    text = LINK_RE.sub(lambda m: m.group(1), text)
    return BOLD_RE.sub(lambda m: m.group(1), text)


def kdate(iso):
    return iso.replace("-", ".")


def human_date(iso):
    d = datetime.strptime(iso, "%Y-%m-%d")
    return "%d년 %d월 %d일" % (d.year, d.month, d.day)


def blocks_text(blocks):
    chunks = []
    for b in blocks:
        t = b.get("type")
        if t in ("p", "h2", "h3", "note", "quote"):
            chunks.append(plain(b.get("text", "")))
        elif t in ("ul", "ol"):
            chunks.extend(plain(x) for x in b.get("items", []))
        elif t == "table":
            chunks.extend(plain(str(c)) for c in b.get("head", []))
            for row in b.get("rows", []):
                chunks.extend(plain(str(c)) for c in row)
        elif t == "dl":
            for k, v in b.get("items", []):
                chunks.append(plain(k))
                chunks.append(plain(v))
    return " ".join(chunks)


# --------------------------------------------------------------------------- #
# 본문 렌더링
# --------------------------------------------------------------------------- #
def render_blocks(blocks, toc):
    parts = []
    for block in blocks:
        kind = block.get("type")
        if kind == "h2":
            anchor = toc["n"]
            toc["n"] += 1
            toc["items"].append((anchor, block["text"]))
            parts.append(
                '<h2 id="s%d"><span class="h2-num">%02d</span>%s</h2>'
                % (anchor, toc["n"], inline(block["text"]))
            )
        elif kind == "h3":
            parts.append("<h3>%s</h3>" % inline(block["text"]))
        elif kind == "p":
            parts.append("<p>%s</p>" % inline(block["text"]))
        elif kind == "ul":
            items = "".join("<li>%s</li>" % inline(x) for x in block["items"])
            parts.append("<ul>%s</ul>" % items)
        elif kind == "ol":
            items = "".join("<li>%s</li>" % inline(x) for x in block["items"])
            parts.append("<ol>%s</ol>" % items)
        elif kind == "table":
            head = "".join("<th>%s</th>" % inline(str(c)) for c in block["head"])
            head_cells = block["head"]

            def _td(cell, i):
                label = head_cells[i] if i < len(head_cells) else ""
                return '<td data-label="%s">%s</td>' % (
                    html.escape(str(label), quote=True),
                    inline(str(cell)),
                )

            rows = "".join(
                "<tr>%s</tr>"
                % "".join(_td(c, i) for i, c in enumerate(row))
                for row in block["rows"]
            )
            cap = block.get("caption")
            cap_html = '<caption>%s</caption>' % inline(cap) if cap else ""
            parts.append(
                '<div class="table-wrap"><table>%s<thead><tr>%s</tr></thead>'
                "<tbody>%s</tbody></table></div>" % (cap_html, head, rows)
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
                "<div class=\"dl-row\"><dt>%s</dt><dd>%s</dd></div>"
                % (inline(k), inline(v))
                for k, v in block["items"]
            )
            parts.append('<dl class="dl">%s</dl>' % rows)
    return "\n".join(parts)


# --------------------------------------------------------------------------- #
# 공통 레이아웃
# --------------------------------------------------------------------------- #
def nav(active=""):
    links = [
        ("", "전체"),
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


def header(active="", indent=""):
    return f"""{indent}<header class="site-header">
{indent}  <div class="wrap header-inner">
{indent}    <a class="brand" href="/index.html" aria-label="{SITE_NAME} 홈">
{indent}      <span class="brand-mark" aria-hidden="true">₩</span>
{indent}      <span class="brand-text"><strong>{SITE_NAME}</strong><em>{SITE_EN}</em></span>
{indent}    </a>
{indent}    <nav class="site-nav" aria-label="주요 메뉴">{nav(active)}</nav>
{indent}  </div>
{indent}</header>"""


def footer(indent=""):
    year = datetime.now(KST).year
    return f"""{indent}<footer class="site-footer">
{indent}  <div class="wrap">
{indent}    <div class="footer-top">
{indent}      <div>
{indent}        <p class="footer-brand">{SITE_NAME} <span>{SITE_EN}</span></p>
{indent}        <p class="footer-desc">{SITE_DESC}</p>
{indent}      </div>
{indent}      <nav class="footer-nav" aria-label="바닥글 메뉴">
{indent}        <a href="/index.html">전체 글</a>
{indent}        <a href="/category/ipo.html">공모주</a>
{indent}        <a href="/category/money.html">지원금·환급</a>
{indent}        <a href="/category/deal.html">할인·이벤트</a>
{indent}        <a href="/about.html">소개·운영 정보</a>
{indent}      </nav>
{indent}    </div>
{indent}    <div class="disclosure">
{indent}      <p>본 사이트는 정보 제공 목적이며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다.</p>
{indent}      <p>게시된 일정·금액·경품은 작성 시점의 공개 자료를 기준으로 하며, 주최 기관의 사정에 따라 변경되거나 조기 종료될 수 있습니다. 응모·투자·환급 신청 전에 반드시 해당 기관의 공식 안내를 확인하세요.</p>
{indent}    </div>
{indent}    <div class="footer-bottom">
{indent}      <p>© {year} {SITE_NAME}. 운영: {SITE_EN} 편집실 · 발행: {SITE_NAME}</p>
{indent}    </div>
{indent}  </div>
{indent}</footer>"""


def page(title, description, body, canonical, active="", extra_head="", body_class=""):
    full_title = title if title.startswith(SITE_NAME) else f"{title} · {SITE_NAME}"
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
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
<meta name="theme-color" content="#0f766e">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230f766e'/%3E%3Ctext x='32' y='44' font-size='34' font-family='sans-serif' font-weight='700' fill='%23ffffff' text-anchor='middle'%3E%E2%82%A9%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/style.css?v={_asset_version('style.css')}">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME}" href="/rss.xml">
{extra_head}</head>
<body class="{body_class}">
<main>
{header(active)}"""
    # 실제 페이지 조립은 build_* 함수에서 마무리합니다.


def close_page(indent=""):
    return f"""</main>
{footer()}
<script src="/assets/app.js?v={_asset_version('app.js')}" defer></script>
</body>
</html>"""


def shell(title, description, inner, canonical, active="", extra_head="", body_class=""):
    """page() 의 머리말과 footer 를 합쳐 완성된 문서를 돌려줍니다."""
    head = page(title, description, "", canonical, active, extra_head, body_class)
    # head 는 <main> 과 header 까지 포함합니다.
    return head + "\n" + inner + "\n" + close_page()


# --------------------------------------------------------------------------- #
# 카드 / 목록
# --------------------------------------------------------------------------- #
def card(post, indent=""):
    cat = CATEGORIES[post["category"]]
    search = " ".join(
        [post["title"], post["summary"], cat["name"]] + post.get("tags", [])
    ).lower()
    return f"""{indent}<article class="card" data-post data-cat="{post['category']}" data-search="{html.escape(search, quote=True)}">
{indent}  <a href="/posts/{post['slug']}.html">
{indent}    <span class="pill" style="--c:{cat['color']}">{cat['name']}</span>
{indent}    <h3>{html.escape(post['title'])}</h3>
{indent}    <p class="card-summary">{html.escape(post['summary'])}</p>
{indent}    <div class="card-meta"><time datetime="{post['date']}">{kdate(post['date'])}</time><span aria-hidden="true">·</span><span>읽는 시간 {post['reading']}분</span></div>
{indent}  </a>
{indent}</article>"""


def toolbar(cats):
    chips = ['<button type="button" class="chip is-on" data-filter="all">전체</button>']
    for key in CAT_ORDER:
        if key in cats:
            chips.append(
                '<button type="button" class="chip" data-filter="%s" style="--c:%s">%s</button>'
                % (key, CATEGORIES[key]["color"], CATEGORIES[key]["name"])
            )
    return f"""<div class="toolbar">
      <div class="toolbar-row">
        <label class="search">
          <span class="search-icon" aria-hidden="true">⌕</span>
          <input id="q" type="search" inputmode="search" placeholder="키워드로 찾기 (예: 공모주, 환급, 커피)" aria-label="글 검색">
        </label>
        <div class="chips" role="group" aria-label="카테고리 필터">{''.join(chips)}</div>
      </div>
      <p class="result-note" id="result-note" aria-live="polite"></p>
    </div>"""


EMPTY_STATE = """<div class="empty" id="empty" hidden>
        <p class="empty-title">조건에 맞는 글이 없습니다.</p>
        <p>다른 키워드로 검색하거나 필터를 ‘전체’로 바꿔 보세요.</p>
      </div>"""


# --------------------------------------------------------------------------- #
# 빌드
# --------------------------------------------------------------------------- #
def load_posts():
    posts = []
    for path in sorted(POSTS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["reading"] = max(2, round(len(blocks_text(data["blocks"])) / 480))
        data["_file"] = path.name
        posts.append(data)
    posts.sort(key=lambda d: (d["date"], d.get("updated", d["date"]), d["slug"]), reverse=True)
    return posts


def build_index(posts):
    latest = posts[0]
    cat_counts = {k: sum(1 for p in posts if p["category"] == k) for k in CAT_ORDER}
    today = datetime.now(KST).strftime("%Y-%m-%d")

    hero = f"""<section class="hero">
      <div class="wrap">
        <p class="eyebrow">매일 아침, 돈이 되는 것만 골라서</p>
        <h1>오늘 챙길 돈,<br>여기 다 모았습니다</h1>
        <p class="hero-desc">{SITE_DESC} 마감이 임박한 것부터 순서대로 정리합니다.</p>
        <ul class="hero-stats">
          <li><strong>{len(posts)}</strong><span>편의 정리글</span></li>
          <li><strong>{cat_counts['ipo']}</strong><span>공모주 일정</span></li>
          <li><strong>{cat_counts['money']}</strong><span>환급·지원금</span></li>
          <li><strong>{cat_counts['deal']}</strong><span>할인·이벤트</span></li>
        </ul>
        <p class="hero-updated">기준일 {human_date(today)} · 새 글은 보통 평일 오전에 올라옵니다</p>
      </div>
    </section>"""

    lead = f"""<section class="lead">
      <div class="wrap">
        <a class="lead-card" href="/posts/{latest['slug']}.html">
          <div class="lead-text">
            <span class="pill" style="--c:{CATEGORIES[latest['category']]['color']}">이번 주 먼저 볼 글 · {CATEGORIES[latest['category']]['name']}</span>
            <h2>{html.escape(latest['title'])}</h2>
            <p>{html.escape(latest['summary'])}</p>
            <span class="lead-more">읽어 보기 <span aria-hidden="true">→</span></span>
          </div>
        </a>
      </div>
    </section>"""

    cards = "\n".join(card(p) for p in posts)
    listing = f"""<section class="listing">
      <div class="wrap">
        <div class="section-head">
          <h2 class="section-title">전체 글</h2>
          <p class="section-desc">카테고리를 고르거나 키워드로 검색해 보세요.</p>
        </div>
        {toolbar({k: v for k, v in cat_counts.items() if v})}
        <div class="grid" id="grid">
{cards}
        </div>
        {EMPTY_STATE}
      </div>
    </section>"""

    inner = hero + lead + listing
    return shell(
        f"{SITE_NAME} · 지원금·공모주·할인 정보 매일 정리",
        SITE_DESC,
        inner,
        SITE_URL + "/",
        active="",
    )


def build_category(posts, key):
    cat = CATEGORIES[key]
    items = [p for p in posts if p["category"] == key]
    cards = "\n".join(card(p) for p in items)
    hero = f"""<section class="hero hero-sub">
      <div class="wrap">
        <p class="eyebrow"><a href="/index.html">전체 글</a> · 카테고리</p>
        <h1>{cat['name']}</h1>
        <p class="hero-desc">{cat['desc']} 모두 {len(items)}편을 정리했습니다.</p>
      </div>
    </section>"""
    listing = f"""<section class="listing">
      <div class="wrap">
        {toolbar({key: len(items)})}
        <div class="grid" id="grid">
{cards}
        </div>
        {EMPTY_STATE}
      </div>
    </section>"""
    return shell(
        f"{cat['name']} · {SITE_NAME}",
        f"{cat['name']} 관련 정보 {len(items)}편. {cat['desc']}",
        hero + listing,
        f"{SITE_URL}/category/{key}.html",
        active=f"category/{key}.html",
    )


def build_post(post, posts):
    cat = CATEGORIES[post["category"]]
    toc = {"n": 0, "items": []}
    body = render_blocks(post["blocks"], toc)

    toc_html = ""
    if len(toc["items"]) >= 3:
        links = "".join(
            '<li><a href="#s%d">%s</a></li>' % (a, inline(t)) for a, t in toc["items"]
        )
        toc_html = f"""<nav class="toc" aria-label="목차">
        <p class="toc-title">이 글의 목차</p>
        <ol>{links}</ol>
      </nav>"""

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
        <p class="sources-note">모든 수치는 위 공식 페이지에서 확인한 내용이며, 확인일은 {human_date(post.get('checked', post['date']))}입니다. 이후 변경될 수 있으니 응모·신청 전에 다시 확인하세요.</p>
      </section>"""

    # 이전/다음 글
    idx = next(i for i, p in enumerate(posts) if p["slug"] == post["slug"])
    newer = posts[idx - 1] if idx > 0 else None
    older = posts[idx + 1] if idx + 1 < len(posts) else None
    nav_items = ""
    if newer:
        nav_items += f'<a class="post-nav-item" href="/posts/{newer["slug"]}.html"><span>다음 글</span><strong>{html.escape(newer["title"])}</strong></a>'
    if older:
        nav_items += f'<a class="post-nav-item" href="/posts/{older["slug"]}.html"><span>이전 글</span><strong>{html.escape(older["title"])}</strong></a>'

    updated = ""
    if post.get("updated") and post["updated"] != post["date"]:
        updated = f'<span>수정 {kdate(post["updated"])}</span>'

    jsonld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "NewsArticle",
            "headline": post["title"],
            "description": post["summary"],
            "datePublished": post["date"] + "T09:00:00+09:00",
            "dateModified": (post.get("updated") or post["date"]) + "T09:00:00+09:00",
            "inLanguage": "ko-KR",
            "articleSection": cat["name"],
            "mainEntityOfPage": {
                "@type": "WebPage",
                "@id": f"{SITE_URL}/posts/{post['slug']}.html",
            },
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
        },
        ensure_ascii=False,
    )

    inner = f"""<article class="post">
      <div class="wrap post-wrap">
        <nav class="breadcrumb" aria-label="위치">
          <a href="/index.html">홈</a><span aria-hidden="true">›</span><a href="/category/{post['category']}.html">{cat['name']}</a>
        </nav>
        <header class="post-head">
          <span class="pill" style="--c:{cat['color']}">{cat['name']}</span>
          <h1>{html.escape(post['title'])}</h1>
          <p class="post-summary">{html.escape(post['summary'])}</p>
          <div class="post-meta">
            <time datetime="{post['date']}">{human_date(post['date'])}</time>
            {updated}
            <span>읽는 시간 {post['reading']}분</span>
          </div>
          {('<div class="tag-row">' + ''.join('<span class="tag">#%s</span>' % html.escape(t) for t in post['tags']) + '</div>') if post.get('tags') else ''}
        </header>
        {toc_html}
        <div class="post-body">
{body}
        </div>
        {sources}
        <p class="post-disclaimer">이 글은 공개된 공식 자료를 정리한 정보입니다. 최종 판단과 신청은 본인 책임으로 진행해 주세요.</p>
        <nav class="post-nav" aria-label="글 이동">{nav_items}</nav>
        <p class="back-home"><a href="/index.html">← 전체 글 목록으로</a></p>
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
    inner = f"""<section class="hero hero-sub">
      <div class="wrap">
        <p class="eyebrow">소개</p>
        <h1>돈 되는 정보는<br>짧게, 정확하게</h1>
        <p class="hero-desc">{SITE_NAME}({SITE_EN})는 지원금·환급, 공모주 청약 일정, 카드·공공기관 이벤트를 매일 정리하는 생활 금융 정보 사이트입니다.</p>
      </div>
    </section>
    <section class="prose-wrap">
      <div class="wrap prose">
        <h2>무엇을 다루나요</h2>
        <p>크게 세 가지입니다. <strong>공모주</strong>는 그달의 청약 일정과 희망·확정 공모가, 주간사를 표로 정리합니다. <strong>지원금·환급</strong>은 신청하지 않으면 사라지는 제도와 조회 방법을 찾아 안내합니다. <strong>할인·이벤트</strong>는 마감일이 있는 무료 응모와 카드 혜택 중 실제로 참여할 만한 것만 골라 담습니다.</p>

        <h2>어떻게 쓰나요</h2>
        <p>모든 글은 주최 기관의 공식 페이지에서 기간·금액·참여 방법을 직접 확인한 뒤 작성합니다. 확인한 날짜와 출처 링크를 글마다 함께 남기며, 숫자는 확인된 값만 씁니다. 확인되지 않은 내용은 쓰지 않습니다.</p>
        <p>다만 제도와 이벤트는 예고 없이 바뀌거나 조기 마감될 수 있습니다. 글에 적힌 날짜는 확인 시점의 기준이므로, 실제 응모·신청 전에는 꼭 공식 안내를 한 번 더 확인해 주세요.</p>

        <h2>운영 정보</h2>
        <dl class="dl">
          <div class="dl-row"><dt>사이트명</dt><dd>{SITE_NAME} ({SITE_EN})</dd></div>
          <div class="dl-row"><dt>성격</dt><dd>개인이 운영하는 정보 정리 사이트</dd></div>
          <div class="dl-row"><dt>발행 주기</dt><dd>평일 기준 하루 1편 내외, 일정표는 매달 갱신</dd></div>
          <div class="dl-row"><dt>현재 글 수</dt><dd>{len(posts)}편</dd></div>
          <div class="dl-row"><dt>운영</dt><dd>{SITE_EN} 편집실</dd></div>
          <div class="dl-row"><dt>문의·정정 요청</dt><dd>글에 표시된 주최 기관의 공식 창구를 통해 접수하며, 자체 문의 창구는 준비되는 대로 이 페이지에 안내합니다.</dd></div>
        </dl>

        <h2>광고와 링크</h2>
        <p>본 사이트는 정보 제공을 목적으로 하며, 일부 링크는 제휴 마케팅 수수료를 받을 수 있습니다. 수수료 여부가 글의 내용이나 평가에 영향을 주지 않습니다. 사이트 운영을 위한 광고가 게재될 경우 광고임을 명확히 표시합니다.</p>

        <h2>투자와 금융 정보에 대한 안내</h2>
        <p>공모주 청약, 환급금 신청 등 금융 관련 내용은 일반적인 정보 제공일 뿐 투자 권유나 금융 자문이 아닙니다. 공모주는 상장 후 주가가 공모가 아래로 떨어질 수 있으며, 원금 손실이 발생할 수 있습니다. 모든 결정과 그 결과는 본인에게 있습니다.</p>

        <p class="prose-note">개인정보(이름, 연락처, 주민등록번호 등)는 사이트 어디에도 게시하지 않습니다. 글에 표시된 전화번호는 기관 대표 상담번호입니다.</p>
      </div>
    </section>"""
    return shell(
        "소개·운영 정보",
        f"{SITE_NAME} 소개와 운영 정보, 광고·투자 정보 관련 안내입니다.",
        inner,
        SITE_URL + "/about.html",
        active="about.html",
    )


def build_404():
    inner = """<section class="hero hero-sub">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1>페이지를 찾을 수 없습니다</h1>
        <p class="hero-desc">주소가 바뀌었거나 삭제된 글일 수 있습니다. 전체 목록에서 다시 찾아보세요.</p>
        <p class="hero-cta"><a class="btn" href="/index.html">전체 글 보기</a></p>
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
        urls.append(
            (f"{SITE_URL}/posts/{p['slug']}.html", p.get("updated") or p["date"], "0.8")
        )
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
        d = datetime.strptime(p["date"], "%Y-%m-%d").replace(hour=9, tzinfo=KST)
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
                d.strftime("%a, %d %b %Y 09:00:00 +0900"),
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


def main():
    posts = load_posts()
    if not posts:
        raise SystemExit("posts/ 폴더에 글이 없습니다.")

    (ROOT / "index.html").write_text(build_index(posts), encoding="utf-8")

    cat_dir = ROOT / "category"
    cat_dir.mkdir(exist_ok=True)
    for key in CAT_ORDER:
        (cat_dir / f"{key}.html").write_text(
            build_category(posts, key), encoding="utf-8"
        )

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
    for p in posts:
        print("  - posts/%s.html" % p["slug"])


if __name__ == "__main__":
    main()
